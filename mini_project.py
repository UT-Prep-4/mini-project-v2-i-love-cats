#Name:Abour Otto, Kharanshu Sayani, Varnika Verma
#Mini-Project - Build Your Own Game! 

import pandas as pd 
import numpy as np
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def get_title_from_index(index):
  return df[df.index == index]["title"].values[0]
def get_index_from_title(title):
  return df[df.title == title]["index"].values[0]


df = pd.read_csv("movie_dataset.csv")

if 'index' not in df.columns:
  df['index'] = df.index

features = ['keywords', 'cast', 'genres', 'director']
for feature in features:
  df[feature] = df[feature].fillna('')

def combine_features(row):
  try:
    return row['keywords'] + " " + row['cast'] + " " + row['genres'] + " " + row['director']
  except Exception as e:
    print("Error: ", e)
    print(row)

df["combined_features"] = df.apply(combine_features, axis = 1)

cv = CountVectorizer()
count_matrix = cv.fit_transform(df["combined_features"])

cosine_sim = cosine_similarity(count_matrix)

##movie input
while True:
    user_input = input("Enter a movie you enjoy: ").strip()

    if user_input.lower() in df['title'].str.lower().values:
        movie_user_likes = df[df['title'].str.lower() == user_input.lower()]['title'].values[0]
        break
    else:
        print("Sorry, but that movie isn't in the dataset. Please check your spelling, or input a different movie!\n")


#extension for final project - letterboxd
ask_review = input("Would you like to rate the movie and write a review? ").strip().lower()

if ask_review in ['yes', 'y']:
    while True:
        rating = input("Rate the movie from 1 to 5 stars: ").strip()
        if rating.isdigit() and 1 <= int(rating) <= 5:
            rating = int(rating)
            break
        else:
            print("Please enter a valid rating between 1 and 5.")
  
    review = input("Now write your review: ").strip()
    print("\nThank you for your feedback!")

else:
    print("\nOkay, moving straight to recommendations.")


movie_index = get_index_from_title(movie_user_likes)
similar_movies = list(enumerate(cosine_sim[movie_index]))
sorted_similar_movies = sorted(similar_movies, key = lambda x : x[1], reverse = True)

#final output yessssssssssssss
print(f"\nTop ten movies similar to '{movie_user_likes}':\n")
i = 0
for element in sorted_similar_movies:
    if get_title_from_index(element[0]).lower() == movie_user_likes.lower():
        continue

    print(f"{i + 1}. {get_title_from_index(element[0])}")
    i = i + 1
    if i >= 10:
        break
