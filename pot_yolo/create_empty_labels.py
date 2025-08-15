#!/usr/bin/env python3
"""
validation JSON 파일들에 대응하는 빈 YOLO 라벨 파일들을 생성하는 스크립트
"""

import os
import json

def create_empty_labels():
    """validation JSON 파일들에 대응하는 빈 YOLO 라벨 파일들을 생성"""
    
    # 경로 설정
    valid_json_dir = "/Users/imchang-geon/Desktop/test_yolo/valid_josn/ann"
    valid_labels_dir = "/Users/imchang-geon/Desktop/test_yolo/valid/labels"
    
    # 생성된 파일 수 카운터
    created_count = 0
    
    # valid/labels 디렉토리 확인 및 생성
    os.makedirs(valid_labels_dir, exist_ok=True)
    
    # JSON 파일들을 순회하며 빈 TXT 파일 생성
    for json_file in os.listdir(valid_json_dir):
        if json_file.endswith('.json'):
            # JSON 파일명에서 이미지명 추출 (Japan_000007.jpg.json -> Japan_000007.jpg)
            image_name = json_file.replace('.json', '')
            # 라벨 파일명 생성 (Japan_000007.jpg -> Japan_000007.txt)
            label_name = image_name.replace('.jpg', '.txt')
            label_path = os.path.join(valid_labels_dir, label_name)
            
            # JSON 파일 읽기
            json_path = os.path.join(valid_json_dir, json_file)
            with open(json_path, 'r') as f:
                data = json.load(f)
            
            # objects가 비어있는지 확인
            if len(data.get('objects', [])) == 0:
                # 빈 라벨 파일 생성
                with open(label_path, 'w') as f:
                    pass  # 빈 파일 생성
                created_count += 1
            else:
                print(f"Warning: {json_file} has objects, but they were not processed")
    
    print(f"Created {created_count} empty label files in {valid_labels_dir}")
    
    # data.yaml 업데이트 제안
    print("\n다음 단계:")
    print("1. data.yaml에서 val 경로를 valid로 변경하세요:")
    print("   val: valid")
    print("2. 또는 현재 설정(train과 val 모두 train 사용)을 유지하세요")

if __name__ == "__main__":
    create_empty_labels()
