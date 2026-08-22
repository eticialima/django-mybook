from datetime import date

from django.core.management.base import BaseCommand

from mybook.models import Author, Book


class Command(BaseCommand):
    help = "Cria dados de demonstracao para autores e livros."

    def handle(self, *args, **options):
        demo_data = [
            {
                "author": {
                    "email": "machado@example.com",
                    "defaults": {
                        "first_name": "Machado",
                        "last_name": "de Assis",
                    },
                },
                "books": [
                    {
                        "title": "Dom Casmurro",
                        "description": "Romance classico para demonstracao da aplicacao.",
                        "pub_data": date(1899, 1, 1),
                    },
                    {
                        "title": "Memorias Postumas de Bras Cubas",
                        "description": "Livro de exemplo vinculado ao mesmo autor.",
                        "pub_data": date(1881, 1, 1),
                    },
                ],
            },
            {
                "author": {
                    "email": "clarice@example.com",
                    "defaults": {
                        "first_name": "Clarice",
                        "last_name": "Lispector",
                    },
                },
                "books": [
                    {
                        "title": "A Hora da Estrela",
                        "description": "Outro registro de exemplo para popular o sistema.",
                        "pub_data": date(1977, 1, 1),
                    },
                ],
            },
        ]

        created_authors = 0
        created_books = 0

        for item in demo_data:
            author_data = item["author"]
            author = Author.objects.filter(email=author_data["email"]).order_by("id").first()
            if author is None:
                author = Author.objects.create(
                    email=author_data["email"],
                    **author_data["defaults"],
                )
                created_authors += 1

            for book_data in item["books"]:
                book_exists = Book.objects.filter(
                    author=author,
                    title=book_data["title"],
                ).exists()
                if not book_exists:
                    Book.objects.create(
                        author=author,
                        title=book_data["title"],
                        description=book_data["description"],
                        pub_data=book_data["pub_data"],
                    )
                    created_books += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Seed concluido: {created_authors} autor(es) e {created_books} livro(s) criados."
            )
        )
