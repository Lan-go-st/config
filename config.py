"""
用于配置投满分项目的数据路径
"""

class Config(object):
    def __init__(self):
        """
        4个配置路径 训练，测试，验证和标签路径
        """

        self.train_path = './train.txt'
        self.test_path = './test.txt'
        self.validation_path = './dev.txt'
        self.label_path = './class.txt'


if __name__ == '__main__':
    config = Config()
    print(f"训练集数据：{config.train_path}")
    print(f"测试集数据{config.test_path}")
    print(f"验证集数据{config.validation_path}")
    print(f"标签:{config.label_path}")