# FANUC Robot Descriptions

<p align="center">
  <img src="docs/images/crx_10ia_l.png" width="640" alt="FANUC CRX-10iA/L shown in RViz">
</p>

<p align="center">
  <a href="https://github.com/sshaizkhan/fanuc_robot_descriptions/actions/workflows/ci.yml"><img src="https://github.com/sshaizkhan/fanuc_robot_descriptions/actions/workflows/ci.yml/badge.svg?branch=master" alt="CI"></a>
  <a href="https://docs.ros.org/en/humble/"><img src="https://img.shields.io/badge/ROS_2-Humble_|_Jazzy-blue" alt="ROS 2 Humble and Jazzy"></a>
  <a href="#license"><img src="https://img.shields.io/badge/license-BSD--3--Clause-blue" alt="License: BSD-3-Clause"></a>
</p>

**ROS 2 URDF/xacro descriptions of 39 FANUC robots**, from the LR Mate series to the M-900iB/700, with the CRX-10iA/L and other cobots.
Each has visual and collision meshes and joint limits. A launch file shows them in RViz, with a slider for every joint.

## What you get

- **Open licenses only.** Every model comes from an openly licensed ROS package. [THIRD_PARTY.md](THIRD_PARTY.md) names
  the source, the authors and the license of each one.
- **Two files per robot.** A complete URDF to look at, and a macro to put the robot into your own cell.
- **One convention for all models.** Links and joints are numbered from the base (`joint_1`, `joint_2`, ...), tools go on
  `tool0`, and a prefix keeps several robots apart.
- **Meshes that stay small.** Simplified and stored compressed: about 9 MB to download, 24 MB on disk.
- **Checked models.** [CI](.github/workflows/ci.yml) tests every model: the links form one tree, the meshes are complete,
  the collision meshes fit the visual ones, and the main joints turn in the [directions below](#joint-directions).

## Quick start

You need [ROS 2 Humble](https://docs.ros.org/en/humble/Installation.html) or
[Jazzy](https://docs.ros.org/en/jazzy/Installation.html), git and gzip.

```bash
mkdir -p ~/ros2_ws/src && cd ~/ros2_ws/src
git clone https://github.com/sshaizkhan/fanuc_robot_descriptions.git
(cd fanuc_robot_descriptions && scripts/setup-git-filters.sh)
```

> [!IMPORTANT]
> Do not skip `setup-git-filters.sh`. The visual meshes (`*.dae`) are stored gzip-compressed, and RViz cannot read them
> until this script has registered the `daegz` git filter and unpacked them. Run it once, right after cloning and from
> inside the clone: it checks out all files again, so uncommitted changes are lost.

```bash
cd ~/ros2_ws
source /opt/ros/$ROS_DISTRO/setup.bash # humble or jazzy
rosdep install --from-paths src --ignore-src -y
colcon build --symlink-install --packages-select fanuc_robot_descriptions
source install/setup.bash
ros2 launch fanuc_robot_descriptions view_robot.launch.py description_file:=crx_10ia_l.urdf.xacro
```

RViz opens, with a window that has one slider per joint.

| Launch argument | Default | Meaning |
|---|---|---|
| `description_file` | `crx_10ia_l.urdf.xacro` | Name from the [model list](#models) plus `.urdf.xacro` |
| `prefix` | empty | Prefix for all link and joint names |

## Use a robot in your own xacro

```xml
<xacro:include filename="$(find fanuc_robot_descriptions)/urdf/crx_10ia_l_macro.xacro"/>

<link name="world"/>
<xacro:crx_10ia_l prefix="left_" parent="world">
  <origin xyz="0 0 0" rpy="0 0 0"/>
</xacro:crx_10ia_l>
```

Attach tools to `<prefix>tool0`, here `left_tool0`. Add `<exec_depend>fanuc_robot_descriptions</exec_depend>` to your
`package.xml`.

## Joint directions

Joints turn the way the robot controller counts them:

| Joint | Positive direction |
|---|---|
| `joint_2` | Leans the arm forward |
| `joint_3` | Raises the forearm |
| `joint_5` | Raises the tool. On arms with five axes this is `joint_4` |

`joint_3` is the angle at the elbow. Most FANUC controllers count J3 from the floor instead. For those,
`joint_3` = J3 + J2. The M-430iA robots differ: `joint_3` lowers the forearm.

## Models

<details>
<summary><b>All 39 models</b></summary>

| Robot | Name | Joints |
|---|---|--:|
| FANUC CR-35iA | `cr_35ia` | 6 |
| FANUC CR-7iA | `cr_7ia` | 6 |
| FANUC CR-7iA/L | `cr_7ia_l` | 6 |
| FANUC CRX-10iA/L | `crx_10ia_l` | 6 |
| FANUC LR Mate 200iB | `lr_mate_200ib` | 6 |
| FANUC LR Mate 200iB/3L | `lr_mate_200ib_3l` | 6 |
| FANUC LR Mate 200iC | `lr_mate_200ic` | 6 |
| FANUC LR Mate 200iC/5F | `lr_mate_200ic_5f` | 5 |
| FANUC LR Mate 200iC/5H | `lr_mate_200ic_5h` | 5 |
| FANUC LR Mate 200iC/5HS | `lr_mate_200ic_5hs` | 5 |
| FANUC LR Mate 200iC/5L | `lr_mate_200ic_5l` | 6 |
| FANUC LR Mate 200iD | `lr_mate_200id` | 6 |
| FANUC LR Mate 200iD/4S | `lr_mate_200id_4s` | 6 |
| FANUC LR Mate 200iD/4SC | `lr_mate_200id_4sc` | 6 |
| FANUC LR Mate 200iD/4SH | `lr_mate_200id_4sh` | 5 |
| FANUC LR Mate 200iD/7H | `lr_mate_200id_7h` | 5 |
| FANUC LR Mate 200iD/7L | `lr_mate_200id_7l` | 6 |
| FANUC LR Mate 200iD/7LC | `lr_mate_200id_7lc` | 6 |
| FANUC M-10iA | `m_10ia` | 6 |
| FANUC M-10iA/7L | `m_10ia_7l` | 6 |
| FANUC M-16iB/20 | `m_16ib_20` | 6 |
| FANUC M-20iA | `m_20ia` | 6 |
| FANUC M-20iA/10L | `m_20ia_10l` | 6 |
| FANUC M-20iB/25 | `m_20ib_25` | 6 |
| FANUC M-430iA/2F | `m_430ia_2f` | 5 |
| FANUC M-430iA/2P | `m_430ia_2p` | 6 |
| FANUC M-6iB | `m_6ib` | 6 |
| FANUC M-6iB/6S | `m_6ib_6s` | 6 |
| FANUC M-710iC/45M | `m_710ic_45m` | 6 |
| FANUC M-710iC/50 | `m_710ic_50` | 6 |
| FANUC M-900iA/260L | `m_900ia_260l` | 6 |
| FANUC M-900iB/700 | `m_900ib_700` | 6 |
| FANUC R-1000iA/80F | `r_1000ia_80f` | 6 |
| FANUC R-2000iB/210F | `r_2000ib_210f` | 6 |
| FANUC R-2000iC/125L | `r_2000ic_125l` | 6 |
| FANUC R-2000iC/165F | `r_2000ic_165f` | 6 |
| FANUC R-2000iC/210F | `r_2000ic_210f` | 6 |
| FANUC R-2000iC/210L | `r_2000ic_210l` | 6 |
| FANUC R-2000iC/270F | `r_2000ic_270f` | 6 |

</details>

## Layout

| Path | Contents |
|---|---|
| `urdf/<model>.urdf.xacro` | Complete robot, fixed to `world` |
| `urdf/<model>_macro.xacro` | Macro to include in another xacro |
| `config/<model>/joint_limits.yaml` | Joint limits in radians and rad/s |
| `meshes/<model>/visual/` | Coloured COLLADA meshes, in millimetres |
| `meshes/<model>/collision/` | Convex STL meshes, in millimetres |
| `launch/`, `rviz/` | Launch file and RViz settings |
| `catalog.yaml`, `images/` | Name, payload, reach and picture of every model, for the [assistant](#related-projects) |
| `LICENSES/` | Texts of the licenses of the models |
| `scripts/` | Git filter setup |
| `test/` | Test of the joint directions |

## Limitations

- **2 models have rods or balancers beside the arm** (`m_900ia_260l`, `m_900ib_700`). They follow
  a joint of the arm through mimic joints, which is close to the real motion but not exact. Leave these joints out of controllers.
- **Collision meshes are convex hulls.** They are a little larger than the links, and close hollows.
- **No inertial data.** The models suit visualization and kinematics, not dynamics simulation.

## Contributing

CI runs the checks of the [Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant)
on every pull request. To run them yourself, build the package, clone the assistant next to it and run from `~/ros2_ws`:

```bash
git clone https://github.com/sshaizkhan/robot-description-setup-assistant.git ~/rdsa
~/rdsa/tools/robot_check/check.sh src/fanuc_robot_descriptions 15
```

- **A new model needs an open license.** Add its source, authors and license to [THIRD_PARTY.md](THIRD_PARTY.md). Models
  taken from simulation software, or CAD files from the manufacturer without written permission, cannot be accepted.
- Commit meshes only from a clone in which `scripts/setup-git-filters.sh` has run, so that git stores them compressed. Run
  it before you change any file.
- Keep the committed files below 15 MB in total and 5 MB each. Git keeps every version of a mesh, so simplify it before
  the first commit. The check looks at the last commit.
- A new robot also needs a row in the [model list](#models), an entry in `catalog.yaml` and a picture in `images/`.
  The [format of the catalog](https://github.com/sshaizkhan/robot-description-setup-assistant/blob/master/docs/catalog.md)
  is documented in the assistant. A test compares all three with the files.

## Related projects

[Robot Description Setup Assistant](https://github.com/sshaizkhan/robot-description-setup-assistant) shows these robots in
the browser, in 3D, together with Universal Robots arms and Robotiq grippers. The sibling packages work the same way:

| Package | Models |
|---|--:|
| [ABB](https://github.com/sshaizkhan/abb_robot_descriptions) | 26 |
| **FANUC** (this one) | 39 |
| [KUKA](https://github.com/sshaizkhan/kuka_robot_descriptions) | 56 |
| [Yaskawa Motoman](https://github.com/sshaizkhan/yaskawa_robot_descriptions) | 47 |

## License

The models were converted from [ros-industrial/fanuc](https://github.com/ros-industrial/fanuc)
and keep the license of their source, [BSD 3-Clause License](LICENSES/BSD-3-Clause.txt). [THIRD_PARTY.md](THIRD_PARTY.md)
lists it for every model, with the authors and the changes made here. This package's own files are under the
[BSD 3-Clause License](LICENSE).

FANUC product names are trademarks of their owner.
This project is not affiliated with or endorsed by FANUC.
