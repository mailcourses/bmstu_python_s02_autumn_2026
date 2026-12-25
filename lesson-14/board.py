# Написать функцию, которая принимает на вход имя файла и k - количество новых файлов.
# Функция создает k новых файлов с каким-то шаблонным именем (можно тоже параметром функции)
# и записывает в каждый новый файл по очереди строки исходного файла.
# То есть, если k == 2, то все четные строки исходного файла запишутся в один новый файл,
# а все нечетные - в другой.
# Запись каждого нового файла должна проводиться в отдельном потоке.


from queue import Queue
from threading import Thread


def write_file(i, name, queue):
    with open(f"{name}_{i}", "w") as f:
        while True:
            string = queue.get()
            if string is not None:
                f.write(string)
            else:
                break

def write_threads(name, k=2, maxsize=100):
    queues = []
    for i in range(k):
        queues.append(Queue(maxsize=maxsize))
    threads = []
    for i in range(k):
        thread.append(Thread(target=write_file, args=(i, name, queues[i])))

    with open(name, "r", "utf-8") as f:
        for i, string in enumerate(f):
            queues[i % k].put(string)

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()





x = []

def fn(a):
    a = [1, 2, 3]


fn(x)

print(x) # ??? []




# Дескриптор с валидацией
# Дескриптор должен проверять, что присваиваемое значение является строкой
# с длиной не менее трех символов.
# После первого присваивания, последующие попытки присваивания должны приводить к исключению.
# Кроме того, нужен пример использования такого дескриптора.



class DescriptorVal:
    def __set_name__(self, owner, name):
        self.name = name

    def __set__(self, obj, val):
        if hasattr(obj, self.name):
            raise AttributeError("name already setted")

        if not isinstance(val, str) or len(val) < 3:
            raise ValueError("val must be string and >3")

        setattr(obj, self.name, val)

    def __get__(self, obj, objtype):
        if obj is None:
            return None
        return getattr(obj, self.name)


class Custom:
    custom_string = DescriptorVal()



custom = Custom()

custom.custom_string = "Steve"

custom.custom_string = "Bob"  # ValueError()








# Декоратор для корутин, который считает и выводит среднее время работы корутины
# по последним k запускам, для каждого запуска с первого

import asyncio
import time

def decorator(k: int):
    def inner(func):
        array_data: list[float] = [0] * k
        count: int = 0
        async def wrapper(*agrs, **kwagrs):
            nonlocal count
            start = time.time()
            try:
                result = await func(*args, **kwargs)
            finally:
                end = time.time()
                array_data[count % k] = end - start
                count += 1
                print(1/k * sum(array_data) if count > k else 1/count * sum(array_data))
                return result
        return wrapper
    return inner
