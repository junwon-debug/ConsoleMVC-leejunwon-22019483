from consolemvc.models.order import Order, OrderRepository, OrderStatus


def test_order_new_defaults_to_reserved():
    order = Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=5)
    assert order.status == OrderStatus.RESERVED
    assert order.created_at  # non-empty timestamp string


def test_order_to_dict_from_dict_roundtrip():
    order = Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=5)
    d = order.to_dict()
    restored = Order.from_dict(d)
    assert restored == order


def test_repository_add_and_persist(tmp_path):
    path = tmp_path / "orders.json"
    repo = OrderRepository(path)

    order = Order.new(order_id=repo.next_id(), sample_id="S001", customer_name="Acme", quantity=5)
    repo.add(order)

    assert path.exists()
    repo2 = OrderRepository(path)
    orders = repo2.list_all()
    assert len(orders) == 1
    assert orders[0].order_id == "O001"
    assert orders[0].status == OrderStatus.RESERVED


def test_repository_update_status_transitions(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    order = Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=5)
    repo.add(order)

    repo.update_status("O001", OrderStatus.PRODUCING)
    assert repo.find_by_id("O001").status == OrderStatus.PRODUCING

    repo.update_status("O001", OrderStatus.CONFIRMED)
    assert repo.find_by_id("O001").status == OrderStatus.CONFIRMED

    repo.update_status("O001", OrderStatus.RELEASE)
    assert repo.find_by_id("O001").status == OrderStatus.RELEASE


def test_repository_list_by_status(tmp_path):
    repo = OrderRepository(tmp_path / "orders.json")
    repo.add(Order.new(order_id="O001", sample_id="S001", customer_name="Acme", quantity=5))
    repo.add(Order.new(order_id="O002", sample_id="S002", customer_name="Beta", quantity=2))
    repo.update_status("O002", OrderStatus.REJECTED)

    reserved = repo.list_by_status(OrderStatus.RESERVED)
    rejected = repo.list_by_status(OrderStatus.REJECTED)

    assert len(reserved) == 1 and reserved[0].order_id == "O001"
    assert len(rejected) == 1 and rejected[0].order_id == "O002"
