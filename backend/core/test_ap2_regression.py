"""Regressões das melhorias AP2. Executar com python manage.py test core."""
from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.test import TestCase, override_settings
from django.utils import timezone

from . import services
from .exercises import ValidationFailed, save_exercise, serialize_exercise, set_exercise_status
from .models import Attempt, Exercise, ExerciseSession, StudentAchievement


@override_settings(PASSWORD_HASHERS=["django.contrib.auth.hashers.MD5PasswordHasher"])
class AP2RegressionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("seed_demo", "--demo-history", verbosity=0)

    def setUp(self):
        User = get_user_model()
        self.teacher = User.objects.get(username="camila@uea.edu.br")
        self.ana = User.objects.get(username="ana@uea.edu.br")
        self.first = Exercise.objects.get(title="Primeiros Rastros")
        self.second = Exercise.objects.get(title="Conectando Pontos")
        self.draft = Exercise.objects.get(status=Exercise.DRAFT)

    def complete(self, ex):
        ExerciseSession.objects.update_or_create(student=self.ana, exercise=ex,
            defaults={"completed_at": timezone.now(), "xp_awarded": ex.xp})

    def test_new_publication_appends_and_keeps_mission_available(self):
        self.complete(self.first)
        data = serialize_exercise(self.first, full=True)
        data.update(title="Nova missão", missionOrder=1, publish=True)
        new = save_exercise(data, self.teacher)
        self.assertGreater(new.mission_order, self.second.mission_order)
        statuses = {m["id"]: m["status"] for m in services.missions_for(self.ana)}
        self.assertEqual(statuses[self.second.pk], "Disponível")
        self.assertEqual(statuses[new.pk], "Bloqueada")

    def test_in_progress_mission_is_not_locked(self):
        ExerciseSession.objects.create(student=self.ana, exercise=self.second)
        statuses = {m["id"]: m["status"] for m in services.missions_for(self.ana)}
        self.assertEqual(statuses[self.second.pk], "Em andamento")

    def test_master_survives_new_publication(self):
        self.complete(self.first)
        self.complete(self.second)
        set_exercise_status(self.draft, True)
        earned = {a["id"]: a["earned"] for a in services.achievements_for(self.ana)}
        self.assertTrue(earned["master"])
        self.assertTrue(StudentAchievement.objects.filter(student=self.ana, achievement="master").exists())
        self.assertLess(services.student_home(self.ana)["progress"], 100)

    def test_history_blocks_edit_and_unpublish(self):
        ExerciseSession.objects.create(student=self.ana, exercise=self.first)
        old_ids = list(self.first.challenges.values_list("id", flat=True))
        data = serialize_exercise(self.first, full=True)
        data.update(publish=True, title="Alterado")
        with self.assertRaises(ValidationFailed):
            save_exercise(data, self.teacher, instance=self.first)
        with self.assertRaises(ValidationFailed):
            set_exercise_status(self.first, False)
        self.first.refresh_from_db()
        self.assertEqual(self.first.title, "Primeiros Rastros")
        self.assertEqual(old_ids, list(self.first.challenges.values_list("id", flat=True)))

    def test_publish_preserves_challenge_ids(self):
        old_ids = list(self.draft.challenges.values_list("id", flat=True))
        set_exercise_status(self.draft, True)
        self.assertEqual(old_ids, list(self.draft.challenges.values_list("id", flat=True)))

    def test_history_flags_review_without_changing_scoring(self):
        ch = self.first.challenges.get(order=1)
        for correct in (False, True, False, True):
            Attempt.objects.create(student=self.ana, exercise=self.first, challenge=ch,
                kind=ch.kind, order=ch.order, correct=correct)
        self.assertEqual([a["isReview"] for a in services.student_answers(self.ana)], [False, False, True, True])
        self.assertEqual(len(services.scored_attempts(self.ana)), 2)
