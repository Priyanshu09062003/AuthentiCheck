import csv
from faker import Faker
import random
from datetime import datetime, timedelta

# Initialize Faker
fake = Faker()

# Function to generate a random Twitter profile
def generate_fake_profile():
    tweets = generate_fake_tweets()  # Generate the list of tweets
    
    profile = {
        "username": fake.user_name(),
        "profile_picture": fake.image_url(width=200, height=200),
        "bio": fake.sentence(nb_words=6) + " " + random.choice(["#tech", "#music", "#fitness", "#developer"]),
        "followers": random.randint(50, 10000),
        "following": random.randint(50, 5000),
        "likes_by_user": random.randint(50, 5000),
        "num_tweets": len(tweets),  # Number of tweets for this profile
        "tweets": tweets,
        "account_creation_date": fake.date_between(start_date='-5y', end_date='today').strftime("%Y-%m-%d"),
    }
    return profile

# Function to generate random tweets
def generate_fake_tweets():
    tweet_list = []
    for _ in range(random.randint(1, 5)):  # Between 1 to 5 tweets
        tweet = {
            "content": fake.sentence(nb_words=random.randint(5, 15)),
            "likes": random.randint(0, 500),
            "retweets": random.randint(0, 100),
            "timestamp": (datetime.now() - timedelta(days=random.randint(0, 30))).strftime("%Y-%m-%d %H:%M")
        }
        tweet_list.append(tweet)
    return tweet_list

# Write profiles to CSV file (overwriting each time)
def write_profiles_to_csv(file_name, num_profiles):
    with open(file_name, mode='w', newline='', encoding='utf-8') as csv_file:
        fieldnames = ['username', 'profile_picture', 'bio', 'followers', 'following', 'likes_by_user', 'num_tweets', 'account_creation_date', 'tweets']
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        
        # Write the header
        writer.writeheader()

        # Generate and write fake profiles
        for _ in range(num_profiles):
            profile = generate_fake_profile()
            
            # Serialize tweets for CSV storage
            profile['tweets'] = "; ".join([f"{tweet['content']} (Likes: {tweet['likes']}, Retweets: {tweet['retweets']})" for tweet in profile['tweets']])
            
            writer.writerow(profile)

# Overwrite the CSV file with new profiles
if __name__ == "__main__":
    write_profiles_to_csv("fake_twitter_profiles.csv", num_profiles=10)
    print("Fake Twitter profiles saved to 'fake_twitter_profiles.csv'.")
