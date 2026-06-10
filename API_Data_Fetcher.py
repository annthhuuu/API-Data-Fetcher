       


import requests
import json
import os


DATA_FOLDER = 'data'
BASE_URL = 'https://jsonplaceholder.typicode.com'


def ensure_folder(folder):
    """Create the folder if it does not exist."""
    if not os.path.exists(folder):
        os.makedirs(folder)
        print(f'Created folder: {folder}')


def fetch_data(endpoint):
    """Fetch JSON data from the API. Returns list or None if failed."""
    url = BASE_URL + endpoint
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()   
        return response.json()
    except requests.exceptions.ConnectionError:
        print(f'No internet connection. Could not fetch {endpoint}')
        return None
    except requests.exceptions.Timeout:
        print(f'Request timed out for {endpoint}')
        return None
    except requests.exceptions.HTTPError as e:
        print(f'HTTP error for {endpoint}: {e}')
        return None


def save_data(data, filename):
    """Save data to a JSON file inside DATA_FOLDER."""
    filepath = os.path.join(DATA_FOLDER, filename)
    with open(filepath, 'w') as f:
        json.dump(data, f, indent=2)
    return filepath


def main():
    ensure_folder(DATA_FOLDER)


    targets = [
        ('/users',  'users.json'),
        ('/posts',  'posts.json'),
        ('/todos',  'todos.json'),
    ]

    print('ARTCL Data Fetcher starting...\n')

    for endpoint, filename in targets:
        print(f'Fetching {endpoint}...')
        data = fetch_data(endpoint)

        if data is not None:
            path = save_data(data, filename)
            print(f'Saved {len(data)} records to {path}')
        else:
            print(f'Skipped {filename} due to error')
        print()

    print('Done.')


if __name__ == '__main__':
    main()
