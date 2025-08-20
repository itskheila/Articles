class Author:
    def __init__(self, name):
        self._name = name

    @property
    def name(self):
        return self._name

    def articles(self):
        from .article import Article
        my_articles = []
        for article in Article.all:
            if article.author == self:
                my_articles.append(article)
        return my_articles

    def magazines(self):
        my_magazines = []
        for article in self.articles():
            if article.magazine not in my_magazines:
                my_magazines.append(article.magazine)
        return my_magazines

    def add_article(self, magazine, title):
        from .article import Article
        return Article(self, magazine, title)

    def topic_areas(self):
        if not self.articles():
            return None
        categories = []
        for magazine in self.magazines():
            if magazine.category not in categories:
                categories.append(magazine.category)
        return categories