def top_n(items,n):
    """Return the top n items from the list in descending order.
    Args:
        items (list): A list of comparable items.
        n (int): The number of top items to return.
        
    Returns:
        list: A list of the top n items in descending order.
    Example:
        >>> top_n([1, 3, 2, 5, 4], 3)
        [5, 4, 3]
    
    """
    for i in range(n): #keep running the loop n times
        for j in range(0, len(items)-i-1):
            
            if items[j] > items[j+1]: # if this item is greater than the next item
                # swap them
                items[j], items[j+1] = items[j+1], items[j]
    top_n=items[-n:] #get the last n items
    return top_n[::-1] #return the top n items in descending order