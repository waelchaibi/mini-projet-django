from django.core.management.base import BaseCommand
from shop.models import Product


class Command(BaseCommand):
    help = 'Ajoute des produits de démo'

    def handle(self, *args, **options):
        Product.objects.all().delete()

        products = [
            {
                'name': 'Clavier Mécanique Neon',
                'description': 'Clavier RGB avec switches bleus. Parfait pour le gaming cyberpunk. Rétroéclairage vert néon inclus.',
                'price': 89.99,
                'category': 'hardware',
            },
            {
                'name': 'Casque Audio Pulse',
                'description': 'Casque sans fil avec son surround 7.1. Design violet néon, micro rétractable.',
                'price': 129.00,
                'category': 'hardware',
            },
            {
                'name': 'Souris Laser X9',
                'description': 'Souris gaming 16000 DPI, 8 boutons programmables. Glow jaune/violet.',
                'price': 49.90,
                'category': 'hardware',
            },
            {
                'name': 'Licence Antivirus Shadow',
                'description': 'Protection complète pendant 1 an. Firewall intelligent et VPN intégré.',
                'price': 39.99,
                'category': 'software',
            },
            {
                'name': 'Suite Office Neon',
                'description': 'Traitement de texte, tableur et présentation. Licence perpétuelle.',
                'price': 79.00,
                'category': 'software',
            },
            {
                'name': 'Tapis de souris XL',
                'description': 'Tapis XXL avec motif circuit board. Surface micro-tissée anti-dérapante.',
                'price': 24.50,
                'category': 'accessoire',
            },
            {
                'name': 'Cable USB-C Glow',
                'description': 'Câble USB-C 2m avec LED intégrées. Charge rapide 100W.',
                'price': 15.99,
                'category': 'accessoire',
            },
            {
                'name': 'Lampe LED Cyber',
                'description': 'Lampe d\'ambiance RGB contrôlée par app. 16 millions de couleurs.',
                'price': 34.90,
                'category': 'gadget',
            },
            {
                'name': 'Drone Mini Spy',
                'description': 'Mini drone pliable avec caméra HD. Autonomie 20 min. Mode nuit IR.',
                'price': 199.00,
                'category': 'gadget',
            },
            {
                'name': 'Montre Connectée Pulse',
                'description': 'Smartwatch avec écran AMOLED, GPS et cardio. Bracelet violet néon.',
                'price': 149.99,
                'category': 'gadget',
            },
        ]

        for p in products:
            Product.objects.create(**p)

        self.stdout.write(self.style.SUCCESS(f'{len(products)} produits ajoutés !'))
        self.stdout.write('Ajoute les images via /admin/ (upload depuis le PC).')
