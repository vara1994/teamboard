from django.core.management.base import BaseCommand

from api.models import KBEntry


class Command(BaseCommand):
    help = "Seed the knowledge base with sample Q&A entries"

    def handle(self, *args, **options):
        entries = [
            {
                "question": "What is select_related in Django ORM?",
                "answer": "select_related performs a SQL JOIN and fetches related objects in a single query. Use it for ForeignKey and OneToOneField relationships.",
                "category": KBEntry.Category.DATABASE,
            },
            {
                "question": "When should I use select_related vs prefetch_related?",
                "answer": "Use select_related for single-valued relationships (ForeignKey, OneToOne). Use prefetch_related for multi-valued relationships (ManyToMany, reverse ForeignKey). Both optimize query performance.",
                "category": KBEntry.Category.DATABASE,
            },
            {
                "question": "How does transaction.atomic() work in Django?",
                "answer": "transaction.atomic() wraps database operations in a single transaction. If any operation fails, all changes are rolled back. Use it when multiple writes must succeed or fail together.",
                "category": KBEntry.Category.DATABASE,
            },
            {
                "question": "What is a JWT token and how is it used for authentication?",
                "answer": "A JWT (JSON Web Token) is a signed token containing claims about the user. Clients send it in the Authorization header for JWT authentication on protected API endpoints.",
                "category": KBEntry.Category.API,
            },
            {
                "question": "How do I configure JWT authentication with SimpleJWT?",
                "answer": "Add rest_framework_simplejwt to INSTALLED_APPS and set JWTAuthentication as the default authentication class in REST_FRAMEWORK settings for JWT authentication.",
                "category": KBEntry.Category.API,
            },
            {
                "question": "When should I use Q objects in Django queries?",
                "answer": "Use Q objects when you need complex queries with OR or NOT conditions. For example: Q(question__icontains=term) | Q(answer__icontains=term) searches both fields.",
                "category": KBEntry.Category.DATABASE,
            },
            {
                "question": "How do Django signals work for post_save events?",
                "answer": "Django signals let you run code when model events occur. Connect a post_save receiver to User in signals.py and import it in AppConfig.ready() to auto-create related profiles.",
                "category": KBEntry.Category.FRAMEWORK,
            },
            {
                "question": "What are Django signals and when should I use them?",
                "answer": "Signals django provides decouple side effects from business logic. Use post_save signals when creating related records automatically, like generating an api_key on user registration.",
                "category": KBEntry.Category.FRAMEWORK,
            },
            {
                "question": "How do I deploy a Django app to AWS cloud infrastructure?",
                "answer": "Common cloud deployment options include AWS Elastic Beanstalk, ECS with Docker containers, or EC2 with nginx and gunicorn behind a load balancer.",
                "category": KBEntry.Category.CLOUD,
            },
            {
                "question": "What is the difference between horizontal and vertical scaling in cloud?",
                "answer": "Vertical scaling adds more resources to a single server. Horizontal scaling adds more servers behind a load balancer. Cloud platforms support both approaches.",
                "category": KBEntry.Category.CLOUD,
            },
            {
                "question": "What is REST and why is it used for APIs?",
                "answer": "REST is an architectural style for designing networked applications. REST APIs use HTTP methods and are widely used for backend services and general web integrations.",
                "category": KBEntry.Category.GENERAL,
            },
            {
                "question": "How does prefetch_related optimize database queries?",
                "answer": "prefetch_related runs a separate query and joins in Python. Unlike select_related which uses SQL JOIN, it is ideal for ManyToMany and reverse ForeignKey lookups.",
                "category": KBEntry.Category.DATABASE,
            },
        ]

        created_count = 0
        for entry in entries:
            _, created = KBEntry.objects.get_or_create(
                question=entry["question"],
                defaults={
                    "answer": entry["answer"],
                    "category": entry["category"],
                },
            )
            if created:
                created_count += 1

        self.stdout.write(
            self.style.SUCCESS(f"Seeded {created_count} new KB entries.")
        )
