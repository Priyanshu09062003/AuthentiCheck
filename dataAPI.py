# import tweepy
import numpy as np
import streamlit as st
import pandas as pd
from ntscraper import Nitter
# consumer_key = "SjI7HtDESloR9Q6OfywV1znPe"
# consumer_secret = "OcV9UMoKFQZMNPZX5CePxfuIZOWYKRvxd03TqX4l7IKqZ4rsB1"
# access_token = "1282018640552849410-LxivADpgcDOyuT9Y9ZUoHRpESsQvPk"
# access_token_secret = "yBK13nBFkbrRjKOJm5LpdRYYvbaJZBHTDlYZ4mLZDd08y"

# auth = tweepy.OAuthHandler(consumer_key, consumer_secret)
# auth.set_access_token(access_token, access_token_secret)

# api = tweepy.API(auth)

# scaper = Nitter()

# Specify the instance URL
ntscraper_instance_url = "https://nitter.net"  # A more reliable instance

# Scrape user profile data
# try:
    # user_data = ntscraper.get_user_by_username('beingsalmankhan', instance_url=ntscraper_instance_url)
# while True:
    # dl_tweets = scraper.get_tweets(user, mode='user', until=str(date))['tweets']
    # if len(dl_tweets) == 0: break # break if end of history is reached
# scraper = Nitter()
# random_instance = scraper.get_random_instance()
def data_fetch(twitter_username,tweetsCount,followers,following,likes,count_likes):
    # try:
    #     # Fetch the profile by username
    #     # while True:
    #     info = scraper.get_profile_info(twitter_username)
    #         # if len(info)==1:break
    #     if info is None:
    #         return None
    #     # profile = scraper.get_user_profile(username)
    #     # return profile

    # except Exception as e:  
    #     print(f"An error occurred: {e}")
    #     return None

    # user = api.get_user(screen_name=twitter_username)

    # statuses_count= info['stats']['tweets']
    # followers_count= info['stats']['followers']
    # friends_count= info['stats']['following']
    # favourites_count = info['stats']['likes']
    # listed_count = info['stats']['likes']
    statuses_count= int(tweetsCount)
    followers_count=int(followers)
    friends_count= int(following)
    favourites_count=int(likes)
    listed_count = int(count_likes)
    default_profile = 1
    profile_sidebar_border_color = 1
    profile_background_tile = 1
    profile_sidebar_fill_color = "DDEEF6"
    # description = info['bio']
    description =""
    if profile_sidebar_border_color!= "C0DEED":
        profile_sidebar_border_color = 0
    else:
        profile_sidebar_border_color = 1
    if description =="":
        description =0
    else:
        description=1
    if profile_sidebar_fill_color=="DDEEF6":
        profile_sidebar_fill_color = 1
    else:
        profile_sidebar_fill_color =0
    if default_profile:
        default_profile = 1
    else:
        default_profile =0
    if profile_background_tile:
        profile_background_tile = 1
    else:
        profile_background_tile =0
    final = [statuses_count, followers_count, friends_count, favourites_count,listed_count,default_profile ,profile_sidebar_border_color
                                ,profile_background_tile,profile_sidebar_fill_color,description]
    return final

# --------------------------------------------------------------------------------------------------------------------------
# client = tweepy.Client(bearer_token=bearer_token)
# client = tweepy.Client(
#     consumer_key=consumer_key, consumer_secret=consumer_secret,
#     access_token=access_token, access_token_secret=access_token_secret
# )

# response = client.get_users(ids=user_ids, user_fields=["profile_image_url"])