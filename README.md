# Тестовое задание

## Ссылка на текст задания: 
https://docs.google.com/forms/d/e/1FAIpQLSd26c_iTmKiW7Cme-rDj56ZJuvNvtSaKwPQP9RMc0MILiBv1A/viewform


## Запуск проекта:
    Запуск в Docker контейнере. Для этого выполните следующие шаги:
    1. Скачайте репозиторий проекта на свою локальную машину командой:
        git clone https://github.com/KirillAyvazov/test_case_tasks.git
    2. Перейдите в корень проекта, где находится dockerfile
    3. Выполните команду: docker build -t test_case .
    4. Дождитесь установки всех компонентов
    5. Выполните команду: docker run --name test_case -p 8000:8000 test_case
    6. Для тестирования микросервиса перейдите по адресу: http://127.0.0.1:8000/docs#/
