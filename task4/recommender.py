import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class MovieRecommender:

    def __init__(self, file_name):

        self.data = pd.read_csv(file_name)

        self.vectorizer = TfidfVectorizer()

        self.feature_matrix = self.vectorizer.fit_transform(
            self.data["Genre"]
        )

        self.similarity = cosine_similarity(self.feature_matrix)

    def recommend(self, movie_name, top_n=5):

        movie_name = movie_name.lower()

        matches = self.data[
            self.data["Title"].str.lower() == movie_name
        ]

        if matches.empty:
            return None

        index = matches.index[0]

        similarity_scores = list(
            enumerate(self.similarity[index])
        )

        similarity_scores = sorted(
            similarity_scores,
            key=lambda x: x[1],
            reverse=True
        )

        recommendations = []

        for movie in similarity_scores[1:top_n+1]:
            recommendations.append(
                self.data.iloc[movie[0]]["Title"]
            )

        return recommendations


def main():

    recommender = MovieRecommender("movies.csv")

    print("=" * 55)
    print("      AI MOVIE RECOMMENDATION SYSTEM")
    print("=" * 55)

    while True:

        movie = input("\nEnter a movie (or 'exit'): ")

        if movie.lower() == "exit":
            break

        results = recommender.recommend(movie)

        if results is None:
            print("Movie not found.")
            continue

        print("\nRecommended Movies\n")

        for i, title in enumerate(results, 1):
            print(f"{i}. {title}")


if __name__ == "__main__":
    main()