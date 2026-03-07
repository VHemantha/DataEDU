"""
DataEDU Curriculum Data
Combines all 5 curriculum batches into a single CURRICULUM list.
Each batch contains one category with 5 expanded lessons (600-1500 words each),
including block types: concept, analogy, formula, code, tip, warning, real_world.
Each lesson also includes a references list for further reading.
"""

from curriculum_batch1 import BATCH1
from curriculum_batch2 import BATCH2
from curriculum_batch3 import BATCH3
from curriculum_batch4 import BATCH4
from curriculum_batch5 import BATCH5

CURRICULUM = BATCH1 + BATCH2 + BATCH3 + BATCH4 + BATCH5
