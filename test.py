import requests

while True:
    user=input('You:')
    if user.startswith('/load'):
        path=input('File path:')
        try:
            load=requests.post('http://localhost:8000/load', json={'path': path})
            print(load.status_code)
            print(load.text)
        except Exception as e:
            print(f'Error: {e}')
        continue

    callai=requests.post('http://localhost:8000/ai', json={'text': user})
    print(callai.status_code)
    print(callai.text)
