from disaster_robot.delivery import DeliveryManager, DeliveryState
from disaster_robot.models import Detection


def test_confirms_then_delivers_and_blocks_duplicate():
    manager = DeliveryManager(["duck"], confirmation_frames=2, cooldown_s=10)
    duck = Detection("duck", 0.9, (10, 10, 50, 50))
    assert manager.update([duck], safe=True, armed=True, now=1).state is DeliveryState.CONFIRMING
    assert manager.update([duck], safe=True, armed=True, now=2).deliver
    assert manager.update([duck], safe=True, armed=True, now=3).state is DeliveryState.COOLDOWN


def test_unarmed_inhibits_release():
    manager = DeliveryManager(["turtle"], confirmation_frames=1)
    result = manager.update([Detection("turtle", 0.9, (0, 0, 20, 20))], safe=True, armed=False, now=1)
    assert result.stop and not result.deliver
    assert result.state is DeliveryState.INHIBITED

