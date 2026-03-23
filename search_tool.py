#!/usr/bin/env python3
"""搜索工具核心模块"""

class SearchEngine:
    def __init__(self):
        self.index = {}
    
    def add(self, doc_id, content):
        """添加文档到索引"""
        self.index[doc_id] = content
    
    def search(self, keyword):
        """搜索关键词"""
        results = []
        for doc_id, content in self.index.items():
            if keyword.lower() in content.lower():
                results.append({"id": doc_id, "content": content})
        return results

if __name__ == "__main__":
    # 测试
    engine = SearchEngine()
    engine.add("1", "Python 量化交易教程")
    engine.add("2", "GitHub CLI 使用指南")
    
    print("搜索 'Python':")
    print(engine.search("Python"))
