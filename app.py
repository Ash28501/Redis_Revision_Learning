import redis

def get_redis_client():
    try:
        client =redis.Redis(
            host="localhost",
            port=6379,
            decode_responses=True

        )
        client.ping()
        return client
    
    except redis.ConnectionError as e:
        print("Redis Connection failed:", e)
        return None
    

def save_data(key, value, expire_seconds=10):
    client = get_redis_client()
    if client:
        client.set(key,value,expire_seconds)
        print(f"Saved: {key} = {value}")

def get_data(key):
    client = get_redis_client()
    if client:
        value = client.get(key)
        print(f"Value: {key} = {value}")
        return value
    return None

if __name__ == "__main__":
    # save_data("username:4", "redis_user")
    get_data("username:4")
