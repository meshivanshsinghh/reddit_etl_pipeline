import sys
import types

# The producer imports Kafka and dotenv at module level; stub them so the test runs without a broker.
for name in ['kafka', 'kafka.errors', 'dotenv']:
    sys.modules.setdefault(name, types.ModuleType(name))
sys.modules['kafka'].KafkaProducer = object
sys.modules['kafka.errors'].KafkaError = Exception
sys.modules['dotenv'].load_dotenv = lambda *a, **k: None

from reddit_kafka.producer import RedditJSONProducer


def make_producer():
    producer = RedditJSONProducer.__new__(RedditJSONProducer)
    producer.seen_posts = set()
    return producer


def test_same_post_is_sent_once():
    producer = make_producer()
    post = {'id': 'abc123', 'subreddit': 'energy', 'title': 'Solar prices fall again'}

    assert producer._new_posts([post]) == [post]
    assert producer._new_posts([post]) == []


if __name__ == '__main__':
    test_same_post_is_sent_once()
    print('ok')
