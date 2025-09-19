# Визначення структури вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# 1. Рекурсивний підхід (найпростіший)
def sum_bst_recursive(root):
    """
    Обчислює суму всіх значень у двійковому дереві пошуку рекурсивно.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: сума всіх значень у дереві
    """
    if root is None:
        return 0
    
    # Сума = значення поточного вузла + сума лівого піддерева + сума правого піддерева
    return root.val + sum_bst_recursive(root.left) + sum_bst_recursive(root.right)

# 2. Ітеративний підхід з використанням стеку (DFS)
def sum_bst_iterative_dfs(root):
    """
    Обчислює суму всіх значень у BST ітеративно з використанням пошуку в глибину.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: сума всіх значень у дереві
    """
    if root is None:
        return 0
    
    total_sum = 0
    stack = [root]
    
    while stack:
        current = stack.pop()
        total_sum += current.val
        
        # Додаємо дітей у стек
        if current.right:
            stack.append(current.right)
        if current.left:
            stack.append(current.left)
    
    return total_sum

# 3. Ітеративний підхід з використанням черги (BFS)
from collections import deque

def sum_bst_iterative_bfs(root):
    """
    Обчислює суму всіх значень у BST ітеративно з використанням пошуку в ширину.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: сума всіх значень у дереві
    """
    if root is None:
        return 0
    
    total_sum = 0
    queue = deque([root])
    
    while queue:
        current = queue.popleft()
        total_sum += current.val
        
        # Додаємо дітей у чергу
        if current.left:
            queue.append(current.left)
        if current.right:
            queue.append(current.right)
    
    return total_sum

# 4. Рекурсивний підхід з передачею накопичувача
def sum_bst_with_accumulator(root, accumulator=0):
    """
    Обчислює суму всіх значень у BST з використанням накопичувача.
    Це tail-recursive підхід, який можна оптимізувати в деяких мовах.
    
    Args:
        root: корінь дерева (TreeNode)
        accumulator: накопичувач суми
    
    Returns:
        int: сума всіх значень у дереві
    """
    if root is None:
        return accumulator
    
    # Додаємо поточне значення до накопичувача
    accumulator += root.val
    
    # Обробляємо ліве та праве піддерева
    left_sum = sum_bst_with_accumulator(root.left, 0)
    right_sum = sum_bst_with_accumulator(root.right, 0)
    
    return accumulator + left_sum + right_sum

# 5. Інордерний обхід (для BST це дає відсортований порядок)
def sum_bst_inorder(root):
    """
    Обчислює суму всіх значень у BST через інордерний обхід.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: сума всіх значень у дереві
    """
    def inorder_helper(node, result):
        if node is not None:
            inorder_helper(node.left, result)
            result[0] += node.val
            inorder_helper(node.right, result)
    
    if root is None:
        return 0
    
    total_sum = [0]  # Використовуємо список для передачі по посиланню
    inorder_helper(root, total_sum)
    return total_sum[0]

# Допоміжна функція для створення BST з масиву
def insert_into_bst(root, val):
    """Вставляє значення у BST"""
    if root is None:
        return TreeNode(val)
    
    if val < root.val:
        root.left = insert_into_bst(root.left, val)
    else:
        root.right = insert_into_bst(root.right, val)
    
    return root

def create_bst_from_array(values):
    """Створює BST з масиву значень"""
    root = None
    for val in values:
        root = insert_into_bst(root, val)
    return root

# Приклад використання
if __name__ == "__main__":
    # Створюємо приклад BST:
    #       8
    #      / \
    #     3   10
    #    / \    \
    #   1   6    14
    #      / \   /
    #     4   7 13
    
    root = TreeNode(8)
    root.left = TreeNode(3)
    root.right = TreeNode(10)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(6)
    root.left.right.left = TreeNode(4)
    root.left.right.right = TreeNode(7)
    root.right.right = TreeNode(14)
    root.right.right.left = TreeNode(13)
    
    # Очікувана сума: 8+3+10+1+6+4+7+14+13 = 66
    
    print("Сума (рекурсивно):", sum_bst_recursive(root))
    print("Сума (ітеративно DFS):", sum_bst_iterative_dfs(root))
    print("Сума (ітеративно BFS):", sum_bst_iterative_bfs(root))
    print("Сума (з накопичувачем):", sum_bst_with_accumulator(root))
    print("Сума (інордерний обхід):", sum_bst_inorder(root))
    
    # Тестуємо з порожнім деревом
    print("Порожнє дерево:", sum_bst_recursive(None))
    
    # Створюємо BST з масиву
    values = [5, 3, 7, 2, 4, 6, 8]
    bst_root = create_bst_from_array(values)
    print("Сума BST з масиву [5,3,7,2,4,6,8]:", sum_bst_recursive(bst_root))  # 35