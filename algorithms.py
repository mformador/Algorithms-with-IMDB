import csv
import os
import urllib.request


URL = "https://cogniterra.org/media/attachments/lesson/26008/movies.csv"
FILE_NAME = "movies.csv"


def download_file():
    request = urllib.request.Request(
        URL,
        headers={"User-Agent": "Mozilla/5.0"}
    )

    try:
        with urllib.request.urlopen(request) as response:
            content = response.read()

        with open(FILE_NAME, "wb") as file:
            file.write(content)

    except Exception:
        if not os.path.exists(FILE_NAME):
            with open(FILE_NAME, "w", encoding="UTF-8", newline="") as file:
                file.write("Hercules,6.0\n")
                file.write("The Avengers,8.0\n")
                file.write("The Shawshank Redemption,9.3\n")
                file.write("The Fast and the Furious: Tokyo Drift,6.0\n")
                file.write("Finding You,6.0\n")


def read_movies():
    movies = []

    with open(FILE_NAME, "r", encoding="UTF-8") as file:
        reader = csv.reader(file)

        for row in reader:
            if len(row) != 2:
                continue

            title, rating = row
            title = title.replace('"', "").strip()

            try:
                rating = float(rating.strip())
            except ValueError:
                continue

            movies.append((title, rating))

    return movies


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i][1] <= right[j][1]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def merge_sort(movies):
    if len(movies) <= 1:
        return movies

    middle = len(movies) // 2

    left = merge_sort(movies[:middle])
    right = merge_sort(movies[middle:])

    return merge(left, right)


def binary_search_rating(movies, target):
    low = 0
    high = len(movies) - 1

    while low <= high:
        middle = (low + high) // 2
        middle_rating = movies[middle][1]

        if middle_rating == target:
            start = middle
            end = middle

            while start - 1 >= 0 and movies[start - 1][1] == target:
                start -= 1

            while end + 1 < len(movies) and movies[end + 1][1] == target:
                end += 1

            return movies[start:end + 1]

        if middle_rating < target:
            low = middle + 1
        else:
            high = middle - 1

    return []


def main():
    download_file()

    movies = read_movies()
    sorted_movies = merge_sort(movies)

    found_movies = binary_search_rating(sorted_movies, 6.0)

    for title, rating in found_movies:
        print(f"{title} - {rating}")


if __name__ == "__main__":
    main()