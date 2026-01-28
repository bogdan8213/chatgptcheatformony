Python 3.14.2 (tags/v3.14.2:df79316, Dec  5 2025, 17:18:21) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import praw
... import os
... 
... # Конфигурация Reddit API
... reddit = praw.Reddit(client_id='YOUR_CLIENT_ID', 
...                      client_secret='YOUR_CLIENT_SECRET', 
...                      user_agent='YOUR_USER_AGENT')
... 
... # Функция для поиска и сохранения историй
... def save_stories(subreddit_name, min_words, max_words):
...     # Подключаемся к нужному сабреддиту
...     subreddit = reddit.subreddit(subreddit_name)
...     
...     # Проходим по постам сабреддита
...     for submission in subreddit.hot(limit=100):  # Лимит — 100 самых популярных постов
...         # Проверяем, является ли пост текстовым
...         if not submission.is_self:
...             continue
...         
...         # Получаем текст поста и разделяем на слова
...         post_text = submission.selftext
...         word_count = len(post_text.split())
...         
...         # Фильтруем по количеству слов
...         if min_words <= word_count <= max_words:
...             # Создаем файл с названием поста (вместо символов, которые могут вызвать ошибку в имени файла, заменяем их)
...             filename = f"{submission.title[:50].replace('/', '_').replace('\\', '_')}.txt"
...             
...             # Сохраняем текст в файл
...             with open(filename, 'w', encoding='utf-8') as file:
...                 file.write(post_text)
...             print(f"История '{submission.title}' сохранена в файл '{filename}'.")
... 
... # Запуск функции для поиска и сохранения историй
