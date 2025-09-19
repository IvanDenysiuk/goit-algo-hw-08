# Визначення структури вузла дерева
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

# Ітеративний підхід (більш ефективний за пам'яттю)
def find_min_iterative(root):
    """
    Знаходить найменше значення у двійковому дереві пошуку ітеративно.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: найменше значення у дереві або None, якщо дерево порожнє
    """
    if root is None:
        return None
    
    # У BST найменше значення завжди знаходиться у лівому піддереві
    # Йдемо вліво доки не досягнемо листка
    current = root
    while current.left is not None:
        current = current.left
    
    return current.val

# Рекурсивний підхід
def find_min_recursive(root):
    """
    Знаходить найменше значення у двійковому дереві пошуку рекурсивно.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        int: найменше значення у дереві або None, якщо дерево порожнє
    """
    if root is None:
        return None
    
    # Якщо немає лівого нащадка, то поточний вузол має найменше значення
    if root.left is None:
        return root.val
    
    # Інакше рекурсивно шукаємо у лівому піддереві
    return find_min_recursive(root.left)

# Функція для повернення самого вузла з мінімальним значенням
def find_min_node(root):
    """
    Знаходить вузол з найменшим значенням у двійковому дереві пошуку.
    Корисно для операцій видалення.
    
    Args:
        root: корінь дерева (TreeNode)
    
    Returns:
        TreeNode: вузол з найменшим значенням або None
    """
    if root is None:
        return None
    
    current = root
    while current.left is not None:
        current = current.left
    
    return current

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
    
    # Тестуємо функції
    print("Найменше значення (ітеративно):", find_min_iterative(root))  # 1
    print("Найменше значення (рекурсивно):", find_min_recursive(root))  # 1
    
    min_node = find_min_node(root)
    print("Вузол з найменшим значенням:", min_node.val if min_node else None)  # 1
    
    # Тестуємо з порожнім деревом
    print("Порожнє дерево:", find_min_iterative(None))  # None