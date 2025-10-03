import requests
from fake_useragent import UserAgent


def authenticate_request(api, url):
    headers = {
        'Authorization': 'eyJhbGciOiJFUzI1NiIsImtpZCI6IjIwMjUwNTIwdjEiLCJ0eXAiOiJKV1QifQ.eyJlbnQiOjEsImV4cCI6MTc3MjU2NDM3NSwiaWQiOiIwMTk5MDkzOS01MzVkLTc2NGYtYjllZC05MzQ0MzhiMmEzN2IiLCJpaWQiOjUwMzg4MTcxLCJvaWQiOjQyMDEzNDgsInMiOjEwNzM3NTc5NTAsInNpZCI6IjY1ZDNjYTdkLWJiODYtNDQ5NS1iMjdlLWU3ZWE3YTIwYzgwNSIsInQiOmZhbHNlLCJ1aWQiOjUwMzg4MTcxfQ.GUkwHYGCgVNuNi57YfHsIEN8eMrD5EIQ9PRKGjYYz4TfIn8fOPdU_cTahtFK7AjQgQvsLFw1y6Hl-0YliG46RA'
    }

    params = {'objectIDs': [], 'tagIDs': [], 'nmIDs': [], "timezone": "Europe/Moscow",
              'period': {'begin': '2025-09-01 00:00:00', 'end': '2025-09-02 23:59:59'}, 'page': 1}

    # Отправляем POST-запрос для аутентификации (или другого метода, нужного вам)
    response = requests.post(url, headers=headers, json=params)
    print(response.text)

    if response.status_code == 200:
        print('Аутентификация успешна.')
        return response.json()
    else:
        print(f'Ошибка аутентификации: {response.status_code}')
        return None


if __name__ == "__main__":
    base_api_url = 'https://seller-analytics-api.wildberries.ru/api/v2/nm-report/detail'
    api_key = 'eyJhbGciOiJFUzI1NiIsImtpZCI6IjIwMjUwNTIwdjEiLCJ0eXAiOiJKV1QifQ.eyJlbnQiOjEsImV4cCI6MTc3MjU2NDM3NSwiaWQiOiIwMTk5MDkzOS01MzVkLTc2NGYtYjllZC05MzQ0MzhiMmEzN2IiLCJpaWQiOjUwMzg4MTcxLCJvaWQiOjQyMDEzNDgsInMiOjEwNzM3NTc5NTAsInNpZCI6IjY1ZDNjYTdkLWJiODYtNDQ5NS1iMjdlLWU3ZWE3YTIwYzgwNSIsInQiOmZhbHNlLCJ1aWQiOjUwMzg4MTcxfQ.GUkwHYGCgVNuNi57YfHsIEN8eMrD5EIQ9PRKGjYYz4TfIn8fOPdU_cTahtFK7AjQgQvsLFw1y6Hl-0YliG46RA'
    method_url = f'{base_api_url}'

    result = authenticate_request(api_key, base_api_url)
    if result is not None:
        print(result)