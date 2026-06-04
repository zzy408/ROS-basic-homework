## 基础作业↓

## 基础作业代码及配置文件介绍
基础作业在**homework/basic**中，代码在**basic/src/basic_homework.py**中，并且配置了launch文件便于一键启动小乌龟节点以及8字运动节点。小乌龟运动的线速度，角速度，循环频率，运动半径和走一圈所需的时间等数据都在**figure8_config.yaml**中。
## 代码设计思路
**代码要完成的任务**：先朝一个方向画一个完整的圆，然后反方向画另一个完整的圆，形成 8 字形轨迹。所有固定参数从**YAML**配置文件(**figure8_config.yaml**)中读取。
**代码拆分**：1.声明参数，设置线速度，角速度，循环频率的默认值，当代码运行时会从YAML文件中加载文件中的参数从而覆盖默认值。2.读取参数：用**get_parameter**获得声明的参数并将其赋值给对应的变量。3.计算完成一个完整圆所需的时间: **T = 2π/|ω|**，该数据是小乌龟运动时转一圈实际所需的时间，由于它没有被**declare_parameter**声明和**get_parameter**调用，所以它不会被yaml中设定的**circle_duration**所覆盖。yaml中的**circle_duration**只起到一个记录作用。3.创建发布者，订阅小乌龟话题 **/turtle1/cmd_vel**。4.创建定时器。5.设定状态变量，即开始时间，乌龟运动所处阶段。6.创建定时器回调函数，根据当前阶段发布相应的速度指令。7.设定入口函数，初始化ROS2客户端库并将写好的**Figure8Node**创建节点实例。最后在setup.py中设定启动节点。
## launch文件设置
文件在homework/basic/launch中，文件内设定的启动顺序为先启动turtlesim节点，再定位 YAML 配置文件，最后启动**figure8_node**节点，并从**YAML**文件中加载参数。
## 代码启动流程
进入***/home/zhuziyuan/learn/ROS2_for_learning/ros2_learning/homework/basic**，先colcon build再source install/setup.bash，随后ros2 launch basic figure8.launch.py即可看到小乌龟做8字运动。


## 进阶作业↓

## 进阶作业代码及配置文件介绍
进阶作业在**homework/advanced**中，代码在**homework/advanced/src/cone_map_visualizer.py**中。该工作空间中也配置了launch文件，其目录为**homework/advanced/launch/cone_map.launch.py**。
## 代码设计思路
**代码要完成的任务**：将 **/home/zhuziyuan/learn/ROS2_for_learning/ros2_learning/ros2_homework_advanced/fsd_common_msgs/msg** 中的锥桶颜色及其位置加载到 **/home/zhuziyuan/learn/ROS2_for_learning/ros2_learning/ros2_homework_advanced/map_to_visualize/map_to_visualize_0.db3**地图数据中。随后再将加载了锥桶数据的地图渲染显示到Rviz2中。
**代码拆分**：1.订阅 **/estimation/slam/map** 话题(**fsd_common_msgs/msg/Map**)。2.设定锥桶的位置，尺寸，颜色。3.创建地图回调函数，设定地图坐标系，标定4种颜色的锥桶位置以及它们对应的颜色，将红色、蓝色、黄色和未知颜色的锥桶以 RViz MarkerArray 形式发布，从而在 RViz2 中可视化锥桶地图。4.定入口函数，初始化ROS2客户端库并将写好的**cone_map_visualizer**创建节点实例。最后在setup.py中设定启动节点。
## launch文件设置
launch文件中设定的启动顺序为先发布 world 静态坐标变换，让 world 坐标系在 TF 树中存在，再启动 **cone_map_visualizer** 节点。
## 代码启动流程
1. 播放 **rosbag**: 打开一个终端，cd到 **/home/zhuziyuan/learn/ROS2_for_learning/ros2_learning**后先colcon build 再 source install/setup.bash。随后输入ros2 bag play /home/zhuziyuan/learn/ROS2_for_learning/ros2_learning/ros2_homework_advanced/map_to_visualize/map_to_visualize_0.db3播放地图数据包
2. 启动本节点:打开一个新终端，先source install/setup.bash再输入ros2 launch advanced cone_map.launch.py
3. 启动 RViz2: 打开一个新终端，先source install/setup.bash再输入rviz2
     在 RViz2 中:
     - 将 **Fixed Frame** 设置为 **world**
     - 添加 MarkerArray 显示，话题设为 /cone_map_markers

## 作业遇到的困难
1.在写基础作业时，我遇到了不知该如何判断乌龟所处状态的问题，后来通过AI的提示我决定用设置乌龟状态量phase的方式来解决。
2.在做进阶作业时，我开始不知道启动 **cone_map_visualizer** 节点前需要发布 **world** 静态坐标变换，让 **world** 坐标系在 TF 树中存在，导致了我不管怎么改**Fixed Frame**都无法可视化锥桶。后来也是问了AI才知道需要发布 **world** 静态坐标变换，所以才在launch文件加入了发布 **world** 静态坐标变换的代码。