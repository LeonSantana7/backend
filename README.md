# Django MVC Boilerplate

Uma estrutura inicial reutilizável para projetos Django, desenvolvida a partir do estudo e da aplicação de uma organização arquitetural inspirada no padrão **MVC (Model–View–Controller)**.

## Sobre o projeto

O Django adota nativamente o padrão **MVT (Model–View–Template)**, uma variação conceitualmente relacionada ao MVC, mas com responsabilidades e nomenclaturas próprias.

Este projeto explora uma abordagem arquitetural alternativa: organizar a aplicação Django com base nos princípios do MVC, buscando maior separação de responsabilidades, organização do código e facilidade de manutenção.

Mais do que um boilerplate, o projeto representa um estudo prático de arquitetura de software, explorando como os conceitos do MVC podem ser aplicados ao ecossistema Django.

## Objetivos

- Estudar e aplicar os princípios do padrão MVC em uma aplicação Django.
- Explorar alternativas de organização arquitetural além da estrutura convencional do framework.
- Promover a separação de responsabilidades entre os componentes da aplicação.
- Criar uma base reutilizável para novos projetos.
- Facilitar a manutenção e a evolução do código.

## Tecnologias

- Python
- Django
- MVC — abordagem arquitetural explorada no projeto
- MVT — padrão nativo do Django

## Conceito arquitetural

O projeto parte da distinção entre o padrão nativo do Django e a organização proposta:

| Padrão | Característica |
|---|---|
| MVT | Padrão utilizado nativamente pelo Django, com Models, Views e Templates. |
| MVC | Padrão arquitetural que separa Model, View e Controller. |
| Abordagem do projeto | Estudo de uma organização inspirada no MVC, adaptada à estrutura e ao funcionamento do Django. |

A implementação busca explorar a distribuição de responsabilidades e a organização dos componentes sem ignorar as convenções e particularidades do framework.

## Como executar

Clone o repositório:

```bash
git clone https://github.com/LeonSantana7/boilerplate-django-mvc.git
cd boilerplate-django-mvc
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
source .venv/bin/activate
```

Instale as dependências, conforme o arquivo de dependências disponível no projeto:

```bash
pip install -r requirements.txt
```

Execute as migrações e inicie o servidor:

```bash
python manage.py migrate
python manage.py runserver
```

> Os comandos de instalação e execução devem corresponder aos arquivos e às configurações presentes no repositório.

## Aprendizados

Este projeto envolve o estudo de padrões arquiteturais, a análise das convenções do Django e a aplicação prática de princípios de organização e separação de responsabilidades.

A proposta é compreender não apenas como utilizar o framework, mas também como tomar decisões arquiteturais conscientes ao estruturar aplicações Python.

## Autor

**Leon Santana**

