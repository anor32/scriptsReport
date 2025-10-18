##  проект в рамках тестового задания

пострался соблюсти все условия задачи.
можно передавать другие имена для столбцов чтобы расчиать среднюю цену по брендам,
второй столбец должен быть вычисляемым числовым 
проверки в коде добавил. тесты все написаны  pytest пострался все самое важное покрыть весь основной функционал

основной срипт doreport.py 

#### пример команд для скрипта
`python doreport.py --files csvFiles/products1.csv csvFiles/products2.csv `
![img_1.png](sreens/img_1.png)
почти  ничем не отличается только тут можно передать имя выходного файла
`python doreport.py --files csvFiles/products1.csv csvFiles/products2.csv --report output.txt` 
запуск тестов
![img_2.png](sreens/img_2.png)

запуск тестов
```bash 
  pytest tests/tests.py
```
### краткая инструкция по установке
1 клонировать репозиторий
```bash
    git clone https://github.com/anor32/sciptReport
    cd sciptReport
```

2 создать виртуально окружение либо использовать уже готовое
```bash
    python -m venv venv
    venv/Scripts/activate линукс
```

3 установить зависимости
```
pip install --upgrade pip
pip install -r requirements.txt
```