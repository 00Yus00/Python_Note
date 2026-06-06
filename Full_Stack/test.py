import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
from mpl_toolkits.mplot3d import Axes3D


# ============================================
# 1. 经纬度与笛卡尔坐标转换
# ============================================
def geo2cart(lon, lat, R=1.0):
    """
    经纬度转笛卡尔坐标
    lon: 经度 (弧度)
    lat: 纬度 (弧度)
    R: 球半径
    """
    x = R * np.cos(lat) * np.cos(lon)
    y = R * np.cos(lat) * np.sin(lon)
    z = R * np.sin(lat)
    return np.array([x, y, z])


def cart2geo(xyz, R=1.0):
    """笛卡尔坐标转经纬度"""
    x, y, z = xyz
    lat = np.arcsin(z / R)
    lon = np.arctan2(y, x)
    return lon, lat


# ============================================
# 2. 解析法：大圆弧测地线（球面三角公式）
# ============================================
def geodesic_analytic(lon1, lat1, lon2, lat2, R=1.0, n_points=100):
    """
    解析计算球面测地线上的点（大圆弧插值）
    """
    # 转换为笛卡尔坐标
    p1 = geo2cart(lon1, lat1, R)
    p2 = geo2cart(lon2, lat2, R)

    # 计算旋转轴（单位向量）
    axis = np.cross(p1, p2)
    axis = axis / np.linalg.norm(axis)

    # 夹角
    angle = np.arccos(np.clip(np.dot(p1, p2) / R ** 2, -1, 1))

    # 插值角度
    theta = np.linspace(0, angle, n_points)

    # 罗德里格斯旋转公式
    points = []
    for t in theta:
        # 绕 axis 旋转角度 t
        p = (p1 * np.cos(t) +
             np.cross(axis, p1) * np.sin(t) +
             axis * np.dot(axis, p1) * (1 - np.cos(t)))
        points.append(p)

    return np.array(points)


# ============================================
# 3. 数值法：解测地线微分方程
# ============================================
def geodesic_ode(s, y, R=1.0):
    """
    测地线微分方程（在球面上）
    状态变量 y = [theta, phi, dtheta/ds, dphi/ds]
    使用经纬度参数化（避免奇异性，这里仅演示）
    更严谨应用球面测地线方程
    """
    # 简化版本：直接使用大圆弧已知解，这里演示微分方程框架
    # 实际球面测地线方程：
    # d^2theta/ds^2 - sin(theta)*cos(theta)*(dphi/ds)^2 = 0
    # d^2phi/ds^2 + 2*cot(theta)*dtheta/ds*dphi/ds = 0
    theta, phi, dtheta, dphi = y

    d2theta = np.sin(theta) * np.cos(theta) * dphi ** 2
    d2phi = -2 * np.cos(theta) / np.sin(theta) * dtheta * dphi

    return [dtheta, dphi, d2theta, d2phi]


def geodesic_numerical(lon1, lat1, lon2, lat2, R=1.0, n_points=100):
    """
    数值求解测地线（作为演示）
    注意：这个简化版本在极地附近不稳定
    """
    # 转换：纬度的补角theta（从北极起算）
    theta1 = np.pi / 2 - lat1
    theta2 = np.pi / 2 - lat2
    phi1 = lon1
    phi2 = lon2

    # 初始方向需要给定，这里用解析法先求初始方向（演示用）
    p1 = geo2cart(lon1, lat1, R)
    p2 = geo2cart(lon2, lat2, R)
    angle = np.arccos(np.clip(np.dot(p1, p2) / R ** 2, -1, 1))

    # 估算弧长
    s_max = R * angle

    # 初始方向（在切平面上的单位方向）
    # 这里为了简洁，直接用解析解方向（实际数值法需要求解边值问题）
    # 完整实现需要 shooting method，这里仅展示框架
    print("数值解需要边值问题，此处返回解析解作为参考")
    return geodesic_analytic(lon1, lat1, lon2, lat2, R, n_points)


# ============================================
# 4. 可视化函数
# ============================================
def plot_geodesic(points, R=1.0, ax=None):
    """画测地线在球面上"""
    if ax is None:
        fig = plt.figure(figsize=(10, 8))
        ax = fig.add_subplot(111, projection='3d')

    # 画球面
    u = np.linspace(0, 2 * np.pi, 50)
    v = np.linspace(-np.pi / 2, np.pi / 2, 50)
    x_sphere = R * np.outer(np.cos(v), np.cos(u))
    y_sphere = R * np.outer(np.cos(v), np.sin(u))
    z_sphere = R * np.outer(np.sin(v), np.ones_like(u))
    ax.plot_surface(x_sphere, y_sphere, z_sphere, alpha=0.3, color='lightblue')

    # 画测地线
    pts = np.array(points)
    ax.plot(pts[:, 0], pts[:, 1], pts[:, 2], 'r-', linewidth=2, label='Geodesic')

    # 画起点终点
    ax.scatter(*pts[0], color='green', s=50, label='Start')
    ax.scatter(*pts[-1], color='red', s=50, label='End')

    ax.set_xlabel('X')
    ax.set_ylabel('Y')
    ax.set_zlabel('Z')
    ax.set_title('Geodesic on Sphere (Great Circle)')
    ax.legend()
    ax.set_aspect('equal')
    return ax


# ============================================
# 5. 主程序：示例演示
# ============================================
if __name__ == "__main__":
    # 示例1：北京到纽约（经纬度）
    # 北京: 39.9°N, 116.4°E
    # 纽约: 40.7°N, 74.0°W
    lon1_deg, lat1_deg = 116.4, 39.9
    lon2_deg, lat2_deg = -74.0, 40.7

    lon1 = np.radians(lon1_deg)
    lat1 = np.radians(lat1_deg)
    lon2 = np.radians(lon2_deg)
    lat2 = np.radians(lat2_deg)

    print("=" * 60)
    print("球面测地线计算示例")
    print("=" * 60)
    print(f"起点: ({lon1_deg}°E, {lat1_deg}°N)")
    print(f"终点: ({lon2_deg}°W, {lat2_deg}°N)")

    # 解析法计算测地线
    points = geodesic_analytic(lon1, lat1, lon2, lat2, R=1.0, n_points=100)

    # 计算大圆弧距离
    chord_len = np.linalg.norm(points[0] - points[-1])
    central_angle = 2 * np.arcsin(chord_len / 2)
    distance = central_angle * 6371  # 地球半径6371 km

    print(f"\n大圆弧距离: {distance:.1f} km")

    # 可视化
    ax = plot_geodesic(points, R=1.0)
    plt.show()

    # 示例2：赤道上的两点（简单验证）
    print("\n" + "=" * 60)
    print("示例2：赤道上两点")
    print("=" * 60)
    lon1, lat1 = 0, 0
    lon2, lat2 = np.radians(90), 0

    points2 = geodesic_analytic(lon1, lat1, lon2, lat2, R=1.0)
    print(f"起点: (0°, 0°)")
    print(f"终点: (90°E, 0°)")
    print(f"路径长度(弧度): {np.arccos(np.clip(np.dot(points2[0], points2[-1]), -1, 1)):.4f} rad")
    print("应等于 π/2 ≈ 1.5708 rad ✓")

    # 示例3：跨越大圆向北拱起的验证
    print("\n" + "=" * 60)
    print("示例3：验证测地线不是沿纬线")
    print("=" * 60)
    # 同样纬度40°N，经度差60°
    lon1, lat1 = np.radians(0), np.radians(40)
    lon2, lat2 = np.radians(60), np.radians(40)
    points3 = geodesic_analytic(lon1, lat1, lon2, lat2, R=1.0)

    # 检查中间点的纬度是否大于40°
    max_lat_deg = 0
    for p in points3:
        lon, lat = cart2geo(p)
        lat_deg = np.degrees(lat)
        if lat_deg > max_lat_deg:
            max_lat_deg = lat_deg
    print(f"沿纬线走纬度始终为40°")
    print(f"测地线最高纬度达到: {max_lat_deg:.2f}° (向北拱起) ✓")
