import re
import csv

def main():
    def task1():
        with open('task1-ru.txt', 'r', encoding='utf-8') as file:
            text = file.read()
        print('')
        print('ПЕРВОЕ ЗАДАНИЕ:')
        print('')
        capital_words = re.findall(r'\b[А-ЯA-Z][а-яa-z]*\b', text)
        print("1. Слова, начинающиеся с большой буквы:")
        print(capital_words)
        words_dvoetochie = re.findall(r'\b[А-Яа-яA-Za-z]+\b(?=:)', text)
        print("\n2. Слова, после которых стоит двоеточие:")
        print(words_dvoetochie)  
        return capital_words, words_dvoetochie
    task1()


    def task2():
        with open('task2.html', 'r', encoding='utf-8') as file:
            html_content = file.read()
        print('')
        print('ВТОРОЕ ЗАДАНИЕ:')
        print('')
        closing_tags = re.findall(r'</([a-zA-Z][a-zA-Z0-9]*)>', html_content)
        unique_tags = list(set(closing_tags))
                    
        print('Уникальные закрывающие теги:')
        for tag in sorted(unique_tags):
            print(f"  </{tag}>")
        print(f'\nВсего таких тегов: {len(unique_tags)}')
                    
        return unique_tags
    task2()
        

    def task3():
        with open('task3.txt', 'r', encoding='utf-8') as file:
            text = file.read()
        print('')
        print('ТРЕТЬЕ ЗАДАНИЕ:')
        print('')
        ids = re.findall(r'(?<!\d)(?:[1-9]|[1-9]\d|1\d\d|2[0-4]\d|250)(?!\d)', text)
        surnames = re.findall(r'\b[A-Z][a-z]+\b', text)
        emails = re.findall(r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}', text)
        dates = re.findall(r'\b\d{4}-\d{2}-\d{2}\b', text)
        sites = re.findall(r'https?://[^\s]+', text)

        records_count = min(len(ids), len(surnames), len(emails), len(dates), len(sites))

        records = []
        for i in range(records_count):
            records.append([
                ids[i],
                surnames[i],
                emails[i],
                dates[i],
                sites[i]
            ])

        print(f'Всего записей: {len(records)}\n')

        print('Первые 20 записей:')
        for i, r in enumerate(records[:20], 1):
            print(f'{i}. ID: {r[0]} | Фамилия: {r[1]} | Email: {r[2]} | Дата: {r[3]} | Сайт: {r[4]}')

        with open('task3_output.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['ID', 'Фамилия', 'Email', 'Дата регистрации', 'Сайт'])
            writer.writerows(records)

    task3()
        

    def add_task():
        with open('task_add.txt', 'r', encoding='utf-8') as file:
            text = file.read()
        print('')
        print('ДОПОЛНИТЕЛЬНОЕ ЗАДАНИЕ:')
        print('')
                
        date_patterns = [
            r'\s(\d{1,2}[./-]\d{1,2}[./-]\d{2,4})',  # DD/MM/YYYY или DD-MM-YYYY
            r'\s(\d{4}[./-]\d{1,2}[./-]\d{1,2})',  # YYYY/MM/DD
            r'\s(\d{1,2}\s+[А-Яа-яA-Za-z]+\s+\d{4})',  # 1 января 2025
        ]
                
                
        email_pattern = r'\s([A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[a-z]{2,})'
                
                
        website_pattern = r'\s(https?://(?:www\.)?[a-zA-Z0-9-]+\.[a-zA-Z]{2,}(?:/[^\s]*)?)'
                
        all_dates = []
        for pattern in date_patterns:
            dates_found = re.findall(pattern, text, re.IGNORECASE)
            for date in dates_found:
                if re.search(r'\d', date) and len(date) > 4:
                    all_dates.append(date.strip())
                
        emails_found = re.findall(email_pattern, text)
        emails_found = [email.strip() for email in emails_found]
                
        websites_found = re.findall(website_pattern, text)
        websites_found = [site.strip() for site in websites_found]
        websites_found = [site for site in websites_found if '@' not in site]
                
                # если есть повторы, то убираем
        dates_result = list(dict.fromkeys(all_dates))[:5]
        emails_result = list(dict.fromkeys(emails_found))[:5]
        websites_result = list(dict.fromkeys(websites_found))[:5]
                
        print('Даты:')
        for i, date in enumerate(dates_result, 1):
            print(f"  {i}. {date}")
                
        print('Email адреса:')
        for i, email in enumerate(emails_result, 1):
            print(f"  {i}. {email}")
                
        print('Адреса сайтов:')
        for i, site in enumerate(websites_result, 1):
            print(f"  {i}. {site}")
                
        return dates_result, emails_result, websites_result
    add_task()
        
    
if __name__ == "__main__":
    main()