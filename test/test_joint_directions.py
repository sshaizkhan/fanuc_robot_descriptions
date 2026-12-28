"""Check that every joint turns the way the robot controller counts it.

On FANUC arms joint 2 counts positive as the arm leans forward, joint 3 as the forearm rises
and the joint before the last as the tool rises. With a joint the wrong way round, limits and
joint states are mirrored.

The Robot Description Setup Assistant runs this, and has the module "models":
tools/robot_check/check.sh in that repository.
"""
from models import every_model, joint_axes


@every_model
def test_joint_directions(model, args):
    axes, tool = joint_axes(model, args)
    assert axes["joint_1"][2] > 0.99, "joint_1 must turn about the vertical, upwards"
    assert axes["joint_2"][1] > 0.99, "joint_2 must lean the arm forward"
    if model.startswith("m_430ia_"):
        assert axes["joint_3"][1] > 0.99, "joint_3 must lower the forearm"
        return
    wrist, last = f"joint_{len(axes) - 1}", f"joint_{len(axes)}"
    assert axes["joint_3"][1] < -0.99, "joint_3 must raise the forearm"
    assert axes[wrist][1] < -0.99, f"{wrist} must raise the tool"
    assert axes[last] @ tool[:3, 2] < -0.99, f"{last} must turn against tool0's z axis"
