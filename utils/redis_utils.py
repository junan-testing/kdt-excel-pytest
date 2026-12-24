#!/usr/bin/env python3
# -*- coding : utf-8 -*-
# @Time : 2025/12/22 00:50
# @Author : LYH
# @File : redis_utils.py
# @IDE : PyCharm

import redis


class RedisManager:  # redis管理类
    def __init__(self, host="localhost", port="6379", password=None, db=0,
                 max_connections=10):  # max_connections表示最大连接数
        self.pool = redis.ConnectionPool(host=host,
                                         port=port,
                                         password=password,
                                         db=db,
                                         max_connections=max_connections)
        self.conn = redis.Redis(connection_pool=self.pool)

    def set_string(self, key, value):
        """设置字符型的值"""
        return self.conn.set(key, value)

    def get_string(self, key):
        """获取字符型的值"""
        return self.conn.get(key)  # 返回值是二进制，最好是decode一下转换成utf-8格式

    def add_to_list(self, key, *values):
        """ 添加一个或多个值到列表尾部 """
        for value in values:
            self.conn.rpush(key, value)

    def get_list(self, key):
        """获取列表中的所有值"""
        return self.conn.lrange(key, 0, -1)

    def set_hash(self, key, field, value):
        """
            在哈希表中设置字段的值
            示例：
            redis_manager.set_hash("my_hash", "field1", "value1")
            格式类似于：
                my_hash:
                    field1: value1
        """
        return self.conn.hset(key, field, value)

    def get_hash_field(self, key, field):
        """获取哈希表中指定字段的值"""
        return self.conn.hget(key, field)

    def add_to_set(self, key, *values):
        """添加一个或多个值到集合中"""
        for value in values:
            self.conn.sadd(key, value)

    def get_set(self, key):
        """获取集合中的所有值"""
        return self.conn.smembers(key)

    def add_to_zset(self, key, mapping):
        """ 将一个或多个带有分数的元素添加到有序集合中 """
        return self.conn.zadd(key, mapping)

    def get_zset_range(self, key, start=0, end=-1):
        """ 获取有序集合中指定范围内的元素 """
        return self.conn.zrange(key, start, end, withscores=True)

    def close(self):
        """ 关闭连接 """
        self.conn.connection_pool.disconnect()

    def delete_key(self, key):
        """删除键，不要轻易使用"""
        return self.conn.delete(key)


if __name__ == '__main__':
    # 创建RedisManager,连接Redis
    redis_manager = RedisManager(host="your-rabbitmq-host")
    # 设置字符型值
    redis_manager.set_string("A", "11")
    # 获取字符型值
    print(redis_manager.get_string("A"))
    # 添加多个值到列表尾部
    redis_manager.add_to_list('list1', 'item1', 'item2')
    # 获取列表中的所有值
    print(redis_manager.get_list("list1"))
    # 在哈希表中设置字段的值
    redis_manager.set_hash("jack", "age", "21")
    # 获取哈希表中指定字段的值
    print(redis_manager.get_hash_field("jack", "age"))
    # 添加多个值到集合中
    redis_manager.add_to_set("set1", "1", "2", "AA", "BB", "CCC")
    # 获取集合中的所有值
    print(redis_manager.get_set("set1"))
    # 将多个带有分数的元素添加到有序集合中
    redis_manager.add_to_zset("set2", {"AA": 1, "BB": 2, "CC": 3})
    # 获取有序集合中指定范围内的元素
    print(redis_manager.get_zset_range("set2"))

    # 删除数据
    redis_manager.delete_key("A")
    redis_manager.delete_key("list1")
    redis_manager.delete_key("jack")
    redis_manager.delete_key("set1")
    redis_manager.delete_key("set2")
    # 关闭连接
    redis_manager.close()
