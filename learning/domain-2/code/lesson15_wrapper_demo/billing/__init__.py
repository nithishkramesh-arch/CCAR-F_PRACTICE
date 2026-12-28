# billing/__init__.py (a wrapper): the same function exported under three names
from .refunds import process_refund
from .refunds import process_refund as refund_order
from .refunds import process_refund as issue_refund
