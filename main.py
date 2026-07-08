import socket

import aiohttp


def get_nums_from_matrix_text(matrix: str) -> list[list[int]]:
    matrix_list = matrix.split('\n')

    result = []
    for matrix in matrix_list:
        if '|' not in matrix:
            continue

        split_matrix = matrix.split('|')
        nums_list = []
        for text in split_matrix:
            strip_text = text.strip()

            if strip_text.isnumeric():
                nums_list.append(int(strip_text))

        if nums_list:
            result.append(nums_list)

    return result


def assembling_new_matrix(matrix: list) -> list[int]:
    len_row = len(matrix[0])
    nums_actions = len_row + (len_row - 1)

    order_actions = []
    step = 0
    for i in range(nums_actions):
        if i % 4 == 0 and i != 0:
            step += 1
        order_actions.append(1 + i - (4 * step))

    result = []
    step = 0
    for i in order_actions:
        if i == 1:
            result.extend([m[0 + step] for m in matrix[0 + step:len_row - step]])
            pass
        elif i == 2:
            result.extend(matrix[-1 - step][1 + step:len_row - step])
        elif i == 3:
            algorithm = [m[-1 - step] for m in matrix[0 + step:-1 - step]]
            result.extend(algorithm[::-1])
        elif i == 4:
            algorithm = matrix[0 + step][1 + step:-1 - step]
            result.extend(algorithm[::-1])
            step += 1

    return result


async def get_matrix(url: str) -> list[int]:
    """aiohttp chooses the path of a slow connection, so I use TCPConnector"""
    connector = aiohttp.TCPConnector(family=socket.AF_INET)

    async with aiohttp.ClientSession(connector=connector) as session:
        async with session.get(url) as response:
            response.raise_for_status()
            text_matrix = await response.text()

    matrix_list = get_nums_from_matrix_text(text_matrix)
    return assembling_new_matrix(matrix_list)
