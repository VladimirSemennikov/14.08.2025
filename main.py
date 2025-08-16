"""
Многопоточность
"""
import threading
from threading import Thread

# import time
#
# print("О чем вам напомнить?")
# text = str(input())
# print("Через сколько минут?")
#
# local_time = float(input())
# local_time = local_time * 60
# time.sleep(local_time)
# print(text)



"""
Поток - это параллельно выполняемые задачи.

По умолчанию используется 1 поток - это значит что программа
делает всё по очереди, линейно, без возможности делать несколько
дел одновременно.
"""
#
# import time
# from threading import Thread
#
# def sleepMe(i):
#     print(f"Поток {i} засыпает на 5 секунд\n")
#     time.sleep(5)
#     print(f"Поток {i} сейчас проснулся\n")
# for i in range(10):
#     th = Thread(target=sleepMe, args=(i,))
#     th.start()


# import time
# from threading import Thread

# def remind():
#     print("О чем вам напомнить?")
#     text = input()
#     print("Через сколько минут?")
#
#     local_time = float(input())
#     local_time = local_time * 60
#     time.sleep(local_time)
#     print(text)
# th = Thread(target=remind, args=())
# th.start()
#
# time.sleep(20)
# print("Пока поток работает, мы можем сделать что-нибудь ещё")

# import time
# from threading import Thread
#
# def print_numbers():
#     for i in range(5):
#         time.sleep(1)
#         print(f"Число: {i +1}")
# # Создание потоков
# thread1 = threading.Thread(target=print_numbers)
# thread2 = threading.Thread(target=print_numbers)
#
# # Старт потоков
# thread1.start()
# thread2.start()
#
# # Ожидание завершения потоков.
# thread1.join()
# thread2.join()
#
# print("Все потоки завершены")


# import threading
#
# counter = 0
# lock = threading.Lock()
#
# def increment():
#     global counter
#     for _ in range(100000):
#         with lock:      #блокировка для предотвращения состояния гонки
#             counter += 1
# threds = []
# for _ in range(2):
#     thred = threading.Thread(target=increment)
#     threds.append(thred)
#     thred.start()
# for thred in threds:
#     thred.join()
# print(f"Итоговое значение счетчика: {counter}")


# from concurrent.futures import ThreadPoolExecutor
# import time
# def task(n):
#     time.sleep(1)
#     return f"Задача у нас завершена"
# # Создание пула потоков
#
# with ThreadPoolExecutor(max_workers=3) as executor:
#     futures = [executor.submit(task, i) for i in range(5)]
#
#     for future in futures:
#         print(future.result())


# import threading
# import requests
#
# def fetch_url(url):
#     response = requests.get(url)
#     print(f"Содержимое {url}: {response.text[:1000]}")
#
# urls = ["https://ria.ru/", "https://blog.skillfactory.ru", "https://www.python.org/"]
#
# threads = []
#
# for url in urls:
#     thread = threading.Thread(target=fetch_url, args=(url,))
#     threads.append(thread)
#     thread.start()
# for thread in threads:
#     thread.join()
#
# print("Все запросы завершены!")



import requests
from bs4 import BeautifulSoup

# URL страницы, которую мы хотим спарсить
url = 'http://quotes.toscrape.com'

# Отправляем GET-запрос на указанный URL
response = requests.get(url)

# Проверяем, успешен ли запрос
if response.status_code == 200:
    # Создаем объект BeautifulSoup для парсинга HTML-кода
    soup = BeautifulSoup(response.text, 'html.parser')

    # Находим все элементы с классом 'quote'
    quotes = soup.find_all(class_='quote')
    print(quotes)

    # Перебираем найденные элементы и выводим текст цитат и авторов
#     for quote in quotes:
#         text = quote.find(class_='text').get_text()
#         author = quote.find(class_='author').get_text()
#         print(f'Цитата: {text}\nАвтор: {author}\n')
# else:
#     print(f'Ошибка при запросе: {response.status_code}')