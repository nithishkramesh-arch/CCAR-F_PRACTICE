from app.refunds import refund_amount


def test_damaged_item_gets_full_refund():
    # Arrange
    total = 40.0
    # Act
    result = refund_amount(total, damaged=True)
    # Assert
    assert result == 40.0
