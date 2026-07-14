"""P-3 
Implement a CardHand class that supports a person arranging a group of cards in his or her hand.
The simulator should represent the sequence of cards using a single positional list ADT so that cards 
of the same suit are kept together. Implement this strategy by means of four “fingers” into the hand, 
one for each of the suits of hearts, clubs, spades, and diamonds, so that adding a new card to the 
person’s hand or playing a correct card from the hand can be done in constant time.  
The class should support the following methods:  
● add_card(r, s): Add a new card with rank r and suit s to the hand. 
● play(s): Remove and return a card of suit s from the player’s hand; if there is no card of suit s, 
then remove and return an arbitrary card from the hand.  
● __iter__(): Iterate through all cards currently in the hand.  
● all_of_suit(s): Iterate through all cards of suit s that are currently in the hand """


class _DoublyLinkedBase:

    class _Node:
        __slots__ = '_element', '_prev', '_next'

        def __init__(self, element, prev, next):
            self._element = element
            self._prev = prev
            self._next = next

    def __init__(self):
        self._header = self._Node(None, None, None)
        self._trailer = self._Node(None, None, None)
        self._header._next = self._trailer
        self._trailer._prev = self._header
        self._size = 0

    def __len__(self):
        return self._size

    def _insert_between(self, e, predecessor, successor):
        newest = self._Node(e, predecessor, successor)
        predecessor._next = newest
        successor._prev = newest
        self._size += 1
        return newest

    def _delete_node(self, node):
        predecessor = node._prev
        successor = node._next
        predecessor._next = successor
        successor._prev = predecessor
        self._size -= 1
        element = node._element
        node._prev = node._next = node._element = None
        return element


class PositionalList(_DoublyLinkedBase):

    class Position:

        def __init__(self, container, node):
            self._container = container
            self._node = node

        def element(self):
            return self._node._element

    def _validate(self, p):
        return p._node

    def _make_position(self, node):
        if node is self._header or node is self._trailer:
            return None
        return self.Position(self, node)

    def first(self):
        return self._make_position(self._header._next)

    def after(self, p):
        node = self._validate(p)
        return self._make_position(node._next)

    def add_first(self, e):
        return self._make_position(
            self._insert_between(e, self._header, self._header._next)
        )

    def add_after(self, p, e):
        node = self._validate(p)
        return self._make_position(
            self._insert_between(e, node, node._next)
        )

    def delete(self, p):
        node = self._validate(p)
        return self._delete_node(node)


class CardHand:

    def __init__(self):
        self._list = PositionalList()
        self._suits = ['H', 'C', 'S', 'D']
        self._fingers = {s: None for s in self._suits}

    def add_card(self, r, s):
        card = (r, s)

        if self._fingers[s] is not None:
            pos = self._list.add_after(self._fingers[s], card)
            self._fingers[s] = pos
        else:
            anchor = None
            idx = self._suits.index(s)

            for i in range(idx - 1, -1, -1):
                if self._fingers[self._suits[i]] is not None:
                    anchor = self._fingers[self._suits[i]]
                    break

            if anchor is None:
                pos = self._list.add_first(card)
            else:
                pos = self._list.add_after(anchor, card)

            self._fingers[s] = pos

    def play(self, s):

        if self._fingers[s] is not None:

            pos = self._fingers[s]
            card = pos.element()

            nxt = self._list.after(pos)

            if nxt is not None and nxt.element()[1] == s:
                self._fingers[s] = nxt
            else:
                self._fingers[s] = None

            self._list.delete(pos)
            return card

        if len(self._list) == 0:
            return None

        pos = self._list.first()
        card = pos.element()
        suit = card[1]

        if self._fingers[suit] == pos:
            nxt = self._list.after(pos)
            if nxt is not None and nxt.element()[1] == suit:
                self._fingers[suit] = nxt
            else:
                self._fingers[suit] = None

        self._list.delete(pos)
        return card

    def __iter__(self):
        cursor = self._list.first()
        while cursor is not None:
            yield cursor.element()
            cursor = self._list.after(cursor)

    def all_of_suit(self, s):
        cursor = self._fingers[s]
        while cursor is not None and cursor.element()[1] == s:
            yield cursor.element()
            cursor = self._list.after(cursor)


hand = CardHand()

hand.add_card('A', 'H')
hand.add_card('5', 'H')
hand.add_card('K', 'S')
hand.add_card('10', 'C')
hand.add_card('7', 'D')

print("Cards in hand:")
for card in hand:
    print(card)

print("\nHearts:")
for card in hand.all_of_suit('H'):
    print(card)

print("\nPlayed:", hand.play('H'))

print("\nRemaining cards:")
for card in hand:
    print(card)