from django.db import models


# Linguagens aceitas (os valores são iguais aos do techtinga.csv)
class LinguagemProgramacao(models.TextChoices):
    PYTHON = 'PYTHON', 'Python'
    JS = 'JS', 'JavaScript'
    JAVA = 'JAVA', 'Java'
    CSHARP = 'CSHARP', 'C#'
    CPLUSPLUS = 'CPLUSPLUS', 'C++'
    C = 'C', 'C'
    PHP = 'PHP', 'Php'
    DART = 'DART', 'Dart'
