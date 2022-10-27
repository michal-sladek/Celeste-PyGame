"""this module renders a tree and returns it as a string"""


def clean_up_indents(indents: list = None, separator: str = ''):
    """turns ├ into │ and └ into separator when needed"""
    for i in range(len(indents) - 1):
        if indents[i] == '├':
            indents[i] = '│'
        elif indents[i] == '└':
            indents[i] = separator


def print_indents(indents: list = None, indent: int = 2, separator: str = '') -> str:
    """print indents before printing a vertex in the tree"""
    ret = ''
    clean_up_indents(indents, separator)
    for i in indents:
        ret += str(i)
        for j in range(indent - 1):
            if i in ('├', '└') and j + 2 == indent:
                ret += '>'
            elif i in ('├', '└'):
                ret += '─'
            else:
                ret += separator
    return ret


def count_children(tree: list = None):
    """counts the amount of children a vertex has"""
    list_count = 0
    non_list_count = 0
    for i in tree:
        if isinstance(i, list):
            list_count += 1
        else:
            non_list_count += 1
    if non_list_count > 1 and list_count > 0:
        raise Exception('Invalid tree')
    if non_list_count > 0:
        return non_list_count
    return list_count


def render_tree_recursive(indents: list = None, tree: list = None, indent: int = 2, separator: str = '') -> str:
    """recursively prints the tree and returns it as a string"""
    ret = ''
    #sort out trivial non-list tree inputs and tree inputs of length 1
    if not isinstance(tree, list):
        ret += print_indents(indents, indent, separator)
        ret += str(tree) + '\n'
        return ret
    if len(tree) == 1:
        ret += print_indents(indents, indent, separator)
        ret += str(tree[0]) + '\n'
        return ret

    #find the root
    idx = -1
    for i, x in enumerate(tree):
        if not isinstance(x, list):
            idx = i

    #print root
    ret += print_indents(indents, indent, separator)
    ret += str(tree[idx]) + '\n'

    #count children and print them out
    num_of_children = count_children(tree[1 - idx])
    if num_of_children == 1:
        indents.append('└')
        ret += render_tree_recursive(indents, tree[1 - idx], indent, separator)
        indents.pop()
        return ret

    i = 0
    while i < num_of_children:
        if i + 1 == num_of_children:
            indents.append('└')
        else:
            indents.append('├')

        ret += render_tree_recursive(indents, tree[1 - idx][i], indent, separator)
        indents.pop()
        i += 1

    return ret


def check_input(tree: list, indent: int):
    """checks invalid input"""
    if indent < 1:
        raise Exception('Invalid tree')
    non_list_obj = 0
    list_obj = 0
    for i in tree:
        if isinstance(i, list):
            list_obj += 1
        else:
            non_list_obj += 1
    if non_list_obj > 1:
        raise Exception('Invalid tree')


def render_tree(tree: list = None, indent: int = 2, separator: str = ' ') -> str:
    """overarching function to print the tree"""
    check_input(tree, indent)
    ret = render_tree_recursive([], tree, indent, separator)
    return ret
