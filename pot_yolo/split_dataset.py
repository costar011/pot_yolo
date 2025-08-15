#!/usr/bin/env python3
"""
Train 데이터셋을 train/validation으로 분할하는 스크립트
"""

import os
import shutil
import random
from pathlib import Path

def split_dataset(train_ratio=0.8, seed=42):
    """
    Train 데이터셋을 train/validation으로 분할
    
    Args:
        train_ratio (float): 훈련 데이터 비율 (기본값: 0.8)
        seed (int): 랜덤 시드 (재현 가능한 결과를 위해)
    """
    
    # 경로 설정
    base_dir = Path("/Users/imchang-geon/Desktop/test_yolo")
    train_images_dir = base_dir / "train" / "images"
    train_labels_dir = base_dir / "train" / "labels"
    valid_images_dir = base_dir / "valid" / "images"
    valid_labels_dir = base_dir / "valid" / "labels"
    
    # validation 디렉토리 생성
    valid_images_dir.mkdir(parents=True, exist_ok=True)
    valid_labels_dir.mkdir(parents=True, exist_ok=True)
    
    # 기존 validation 파일들 정리 (혹시 있다면)
    for file in valid_images_dir.glob("*"):
        file.unlink()
    for file in valid_labels_dir.glob("*"):
        file.unlink()
    
    # train 이미지 파일 목록 가져오기
    image_files = list(train_images_dir.glob("*.jpg"))
    
    print(f"Total images: {len(image_files)}")
    
    # 랜덤 시드 설정
    random.seed(seed)
    
    # 파일 목록 셞플
    random.shuffle(image_files)
    
    # train/validation 분할
    split_idx = int(len(image_files) * train_ratio)
    train_files = image_files[:split_idx]
    valid_files = image_files[split_idx:]
    
    print(f"Train files: {len(train_files)}")
    print(f"Validation files: {len(valid_files)}")
    
    # validation 파일들을 이동
    moved_images = 0
    moved_labels = 0
    
    for image_file in valid_files:
        # 이미지 파일명에서 라벨 파일명 생성
        label_filename = image_file.stem + ".txt"
        label_file = train_labels_dir / label_filename
        
        # 이미지 파일 이동
        if image_file.exists():
            shutil.move(str(image_file), str(valid_images_dir / image_file.name))
            moved_images += 1
        
        # 라벨 파일 이동 (있는 경우만)
        if label_file.exists():
            shutil.move(str(label_file), str(valid_labels_dir / label_filename))
            moved_labels += 1
    
    print(f"\n이동 완료:")
    print(f"Images moved: {moved_images}")
    print(f"Labels moved: {moved_labels}")
    
    # 최종 결과 확인
    final_train_images = len(list(train_images_dir.glob("*.jpg")))
    final_train_labels = len(list(train_labels_dir.glob("*.txt")))
    final_valid_images = len(list(valid_images_dir.glob("*.jpg")))
    final_valid_labels = len(list(valid_labels_dir.glob("*.txt")))
    
    print(f"\n최종 결과:")
    print(f"Train - Images: {final_train_images}, Labels: {final_train_labels}")
    print(f"Valid - Images: {final_valid_images}, Labels: {final_valid_labels}")
    
    # data.yaml 업데이트 제안
    print(f"\n다음 단계:")
    print(f"data.yaml에서 val 경로를 다음과 같이 변경하세요:")
    print(f"train: train")
    print(f"val: valid")

if __name__ == "__main__":
    print("Train 데이터셋을 8:2 비율로 분할합니다...")
    split_dataset(train_ratio=0.8)
    print("\n분할 완료!")
