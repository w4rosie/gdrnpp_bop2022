# encoding: utf-8
"""Object metadata for custom mug dataset (Isaac Sim synthetic data)."""
import os
import os.path as osp
import numpy as np
import mmcv

cur_dir = osp.abspath(osp.dirname(__file__))
root_dir = osp.normpath(osp.join(cur_dir, ".."))
output_dir = osp.join(root_dir, "output")
data_root = osp.join(root_dir, "datasets")
bop_root = osp.join(data_root, "BOP_DATASETS/")

dataset_root = osp.join(bop_root, "custom_mug")
model_dir = osp.join(dataset_root, "models")
vertex_scale = 0.001  # mm to meters

objects = ["mug"]
id2obj = {1: "mug"}
obj_num = len(id2obj)
obj2id = {_name: _id for _id, _name in id2obj.items()}

model_paths = [osp.join(model_dir, "obj_{:06d}.ply".format(_id)) for _id in id2obj]
texture_paths = None
model_colors = [((i + 1) * 10, (i + 1) * 10, (i + 1) * 10) for i in range(obj_num)]

# Diameter from models_info.json (in mm, converted to meters)
diameters = np.array([181.54]) / 1000.0

# Camera info (from Isaac Sim generate.py: focalLength=18.147, aperture=20.955)
width = 640
height = 480
zNear = 0.01
zFar = 10.0
center = (height / 2, width / 2)
camera_matrix = np.array([[554.239, 0, 320.0], [0, 554.239, 240.0], [0, 0, 1]])


def get_fps_points():
    """key is str(obj_id)"""
    fps_points_path = osp.join(model_dir, "fps_points.pkl")
    assert osp.exists(fps_points_path), fps_points_path
    return mmcv.load(fps_points_path)


def get_keypoints_3d():
    """key is str(obj_id)"""
    keypoints_3d_path = osp.join(model_dir, "keypoints_3d.pkl")
    if osp.exists(keypoints_3d_path):
        return mmcv.load(keypoints_3d_path)
    return {}


def get_models_info():
    """key is str(obj_id)"""
    models_info_path = osp.join(model_dir, "models_info.json")
    if osp.exists(models_info_path):
        models_info = mmcv.load(models_info_path)
        return models_info
    # Fallback: return manually specified info
    return {
        "1": {
            "diameter": 181.54,
            "min_x": -46.16, "min_y": -46.16, "min_z": 0.0,
            "size_x": 92.32, "size_y": 127.12, "size_z": 90.97,
        }
    }
