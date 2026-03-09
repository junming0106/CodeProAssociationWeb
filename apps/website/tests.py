from django.test import TestCase
from django.urls import reverse

from .forms import LionCupSignupForm
from .models import LionCupSignup


class LionCupLandingViewTests(TestCase):
    def test_lion_cup_landing_get_200(self):
        response = self.client.get(reverse('website:lion_cup_landing'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '大獅盃 Scratch 程式競賽')

    def test_lion_cup_landing_post_success(self):
        payload = {
            'parent_name': '王小明家長',
            'parent_phone': '0912345678',
            'parent_email': 'parent@example.com',
            'student_name': '王小明',
            'student_grade': 'grade_5',
            'preferred_group': 'animation',
            'note': '測試資料',
        }
        response = self.client.post(reverse('website:lion_cup_landing'), data=payload)

        self.assertEqual(response.status_code, 302)
        self.assertTrue(response['Location'].endswith('#signup-form'))
        self.assertEqual(LionCupSignup.objects.count(), 1)
        signup = LionCupSignup.objects.first()
        self.assertEqual(signup.preferred_group, 'animation')
        self.assertEqual(signup.source, 'lion_cup_landing')

    def test_lion_cup_landing_post_invalid(self):
        payload = {
            'parent_name': '王小明家長',
            'parent_phone': '12345',
            'parent_email': 'parent@example.com',
            'student_name': '王小明',
            'student_grade': 'grade_5',
            'preferred_group': 'animation',
        }
        response = self.client.post(reverse('website:lion_cup_landing'), data=payload)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(LionCupSignup.objects.count(), 0)
        self.assertIn('parent_phone', response.context['form'].errors)


class LionCupSignupFormTests(TestCase):
    def test_group_choices_are_fixed_select_options(self):
        form = LionCupSignupForm()
        choices = [value for value, _ in form.fields['preferred_group'].choices]
        labels = [label for _, label in form.fields['preferred_group'].choices]

        self.assertEqual(choices, ['ability', 'animation', 'game'])
        self.assertEqual(labels, ['能力組', '動畫組', '遊戲組'])
