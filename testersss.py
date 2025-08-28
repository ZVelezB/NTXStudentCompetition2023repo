from pprint import pprint

import brainflow
from brainflow.board_shim import BoardShim, BoardIds

board_id = BoardIds.CYTON_DAISY_BOARD.value
pprint(BoardShim.get_board_descr(board_id))
