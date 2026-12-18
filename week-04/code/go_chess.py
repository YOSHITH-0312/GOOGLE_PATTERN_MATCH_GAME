"""Week 4 (Playing Games): chess with one added Go rule, plus Go scoring.

Rules, worked out from the worked example and hint #1:
  * Pieces move and capture exactly like normal chess (never dropped on the
    board). Promotion, en passant and castling never matter.
  * Added Go rule: after every move, any group of same-colour pieces (joined
    orthogonally) with no empty square next to it is captured. The mover's
    opponent is checked first; then the mover's own groups (self-capture is
    allowed, and the opponent gets those prisoners).
  * A move is illegal if it leaves your own king attacked (checked after the
    Go captures).
  * Score at the end = territory + pieces captured, plus 6.5 komi for White.
    Territory = empty regions bordered by only one colour. Pieces are never
    considered dead.
"""
import chess

KOMI = 6.5
DIRS = ((1, 0), (-1, 0), (0, 1), (0, -1))


def groups(board):
    """Yield (colour, squares, liberties) for every group on the board."""
    seen, out = set(), []
    for sq in chess.SQUARES:
        piece = board.piece_at(sq)
        if piece and sq not in seen:
            colour, comp, libs, stack = piece.color, [sq], set(), [sq]
            seen.add(sq)
            while stack:
                s = stack.pop()
                f, r = chess.square_file(s), chess.square_rank(s)
                for df, dr in DIRS:
                    nf, nr = f + df, r + dr
                    if 0 <= nf < 8 and 0 <= nr < 8:
                        t = chess.square(nf, nr)
                        q = board.piece_at(t)
                        if q is None:
                            libs.add(t)
                        elif q.color == colour and t not in seen:
                            seen.add(t)
                            stack.append(t)
                            comp.append(t)
            out.append((colour, comp, libs))
    return out


def territory(board):
    """(white_territory, black_territory) in empty squares."""
    seen, white, black = set(), 0, 0
    for sq in chess.SQUARES:
        if board.piece_at(sq) is None and sq not in seen:
            comp, stack, borders = [sq], [sq], set()
            seen.add(sq)
            while stack:
                s = stack.pop()
                f, r = chess.square_file(s), chess.square_rank(s)
                for df, dr in DIRS:
                    nf, nr = f + df, r + dr
                    if 0 <= nf < 8 and 0 <= nr < 8:
                        t = chess.square(nf, nr)
                        q = board.piece_at(t)
                        if q is None:
                            if t not in seen:
                                seen.add(t)
                                stack.append(t)
                                comp.append(t)
                        else:
                            borders.add(q.color)
            if borders == {True}:
                white += len(comp)
            elif borders == {False}:
                black += len(comp)
    return white, black


class State:
    """A position plus the prisoner counts [taken by White, taken by Black]."""

    def __init__(self, board, captured=None):
        self.board = board
        self.captured = list(captured) if captured else [0, 0]


def play(state, move):
    """Apply a pseudo-legal move with Go captures. None if it leaves the
    mover's own king attacked."""
    mover = state.board.turn
    board = state.board.copy(stack=False)
    cap = list(state.captured)
    if board.piece_at(move.to_square) is not None:
        cap[0 if mover else 1] += 1
    board.push(move)
    for colour, comp, libs in groups(board):          # opponent first
        if colour != mover and not libs:
            for s in comp:
                board.remove_piece_at(s)
                cap[0 if mover else 1] += 1
    for colour, comp, libs in groups(board):          # then own (self-capture)
        if colour == mover and not libs:
            for s in comp:
                board.remove_piece_at(s)
                cap[1 if mover else 0] += 1
    king = board.king(mover)
    if king is None or board.is_attacked_by(not mover, king):
        return None
    return State(board, cap)


def legal(state):
    out = []
    for move in list(state.board.pseudo_legal_moves):
        if move.promotion:
            continue
        nxt = play(state, move)
        if nxt is not None:
            out.append((move, nxt))
    return out


def in_check(board, colour):
    king = board.king(colour)
    return king is not None and board.is_attacked_by(not colour, king)


def is_mate(state):
    """Side to move is checkmated (or its king was captured)."""
    colour = state.board.turn
    if state.board.king(colour) is None:
        return True
    return in_check(state.board, colour) and not legal(state)


def scores(state):
    """(white_score, black_score) including komi for White."""
    tw, tb = territory(state.board)
    return tw + state.captured[0] + KOMI, tb + state.captured[1]


def forced_mates(state, n):
    """All first moves that force mate within n of our moves.
    Returns [(first_move_uci, [(line, final_state), ...]), ...]."""
    results = []
    for move, nxt in legal(state):
        lines = _after(move, nxt, n - 1)
        if lines is not None:
            results.append((move.uci(), lines))
    return results


def _after(move, nxt, k):
    if is_mate(nxt):
        return [([move.uci()], nxt)]
    if k == 0:
        return None
    replies = legal(nxt)
    if not replies:
        return None                                   # stalemate, not mate
    lines = []
    for reply, after_reply in replies:
        found = False
        for move2, nxt2 in legal(after_reply):
            cont = _after(move2, nxt2, k - 1)
            if cont is not None:
                found = True
                for line, final in cont:
                    lines.append(([move.uci(), reply.uci()] + line, final))
        if not found:
            return None
    return lines
