from urllib.request import urlopen
from urllib.parse import urljoin
import re


def website_cont(website):
    try:
        page = urlopen(website)
        html = page.read().decode("utf-8")
        return html

    except Exception as e:
        print(f"Error loading {website}: {e}")
        return ""


def find_websites(html_content):
    pattern = r'href=["\'](.*?)["\']'
    return re.findall(pattern, html_content)


class Stack:
    def __init__(self, size):
        self.data = []
        self.size = size

    def push(self, item):
        if len(self.data) < self.size:
            self.data.append(item)

    def pop(self):
        if not self.data:
            raise IndexError("Stack is empty")

        return self.data.pop()


class HashTable:
    def __init__(self, size=10000):
        self.table = [None] * size
        self.size = size
        self.value = 0

    def _hash(self, item):
        return hash(item) % self.size

    def add_entry(self, item):
        index = self._hash(item)
        original_index = index

        while self.table[index] is not None:

            if self.table[index] == item:
                return False

            index = (index + 1) % self.size

            if index == original_index:
                raise RuntimeError("Hash table is full")

        self.table[index] = item
        self.value += 1

        return True

    def contains(self, item):
        index = self._hash(item)
        original_index = index

        while self.table[index] is not None:

            if self.table[index] == item:
                return True

            index = (index + 1) % self.size

            if index == original_index:
                break

        return False


start_website = ""

websites = Stack(5000)
visited = HashTable(5000)

websites.push(start_website)


def work_on_stack():

    while True:

        try:
            website = websites.pop()

        except IndexError:
            break

        if visited.contains(website):
            continue

        visited.add_entry(website)

        print("Visiting:", website)

        html = website_cont(website)

        for link in find_websites(html):

            full_link = urljoin(website, link)

            if not visited.contains(full_link):
                websites.push(full_link)


work_on_stack()