import pandas as pd
import json


class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        self.file_path = file_path
        self.df = None
        self.unique_tags = None
        self.unique_length = None
        self.unique_language = None
        self.load_posts()

    def load_posts(self):
        with open(self.file_path) as file:
            data = json.load(file)
            self.df = pd.json_normalize(data)
            self.df["length"] = self.df["line_count"].apply(self.categorize_length)

            # get all tags listed in a dataframe
            all_tags = self.df["tags"].apply(lambda x: x).sum()
            self.unique_tags = list(set(all_tags))

            # get all languages listed in a dataframe
            all_languages = self.df["language"].unique().tolist()
            self.unique_language = list(set(all_languages))

            # get all lengths listed in a dataframe
            all_lengths = self.df["length"].unique().tolist()
            self.unique_length = list(set(all_lengths))

    def categorize_length(self, line_count):
        if line_count< 5:
            return "Short"
        elif 5 <= line_count <= 10:
            return "Medium"
        else:
            return "Long"

    def get_tags(self):
        return self.unique_tags

    def get_languages(self):
        return self.unique_language

    def get_lengths(self):
        return self.unique_length

    def get_filtered_posts(self, length, language, tag):
        filtered_posts = self.df[
            (self.df["length"] == length) &
            (self.df["language"] == language) &
            (self.df["tags"].apply(lambda tags: tag in tags))
        ]
        return filtered_posts.to_dict(orient="records")

if __name__ == '__main__':
    fs = FewShotPosts()
    posts = fs.get_filtered_posts(length="Medium", language="English", tag="Hardware")
    print(posts)