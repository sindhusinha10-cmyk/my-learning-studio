"""A tiny local hash-link demonstration, not a cryptocurrency or secure ledger."""
import hashlib
import json


def digest(block):
    encoded = json.dumps(block, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode('utf-8')
    return hashlib.sha256(encoded).hexdigest()


def make_demo():
    first = {'number': 1, 'message': 'A gives B 2 example tokens', 'previous_hash': 'GENESIS'}
    second = {'number': 2, 'message': 'B gives C 1 example token', 'previous_hash': digest(first)}
    return [first, second]


def links_match(blocks):
    return all(blocks[i]['previous_hash'] == digest(blocks[i - 1]) for i in range(1, len(blocks)))


def main():
    blocks = make_demo()
    print('Original block 1 hash:', digest(blocks[0]))
    print('Block 2 stored previous hash:', blocks[1]['previous_hash'])
    print('Links match:', links_match(blocks))
    blocks[0]['message'] = 'A gives B 20 example tokens'
    print('After changing block 1:', digest(blocks[0]))
    print('Block 2 stored previous hash:', blocks[1]['previous_hash'])
    print('Links match:', links_match(blocks))
    print('This shows a broken link, not ownership, consensus, mining or security.')


if __name__ == '__main__':
    main()
