#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
IT岗位求职记录系统
作者：梁子强
学号：20234024
"""

import sys
import os
import sqlite3
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
    QLabel, QLineEdit, QTextEdit, QPushButton, QTableWidget, QTableWidgetItem,
    QHeaderView, QMessageBox, QComboBox, QGroupBox, QFormLayout, QSplitter,
    QFrame, QStatusBar, QFileDialog
)
from PyQt5.QtCore import Qt, QDate, pyqtSignal
from PyQt5.QtGui import QFont, QColor, QBrush, QIcon

class JobRecordSystem(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.init_database()
        self.load_job_records()
    
    def init_ui(self):
        # 设置窗口基本属性
        self.setWindowTitle('IT岗位求职记录系统')
        self.setGeometry(100, 100, 1200, 800)
        
        # 创建状态栏并显示作者信息
        self.statusBar = QStatusBar()
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage('作者：梁子强 | 学号：20234024')
        
        # 创建中央部件和布局
        central_widget = QWidget()
        main_layout = QVBoxLayout(central_widget)
        self.setCentralWidget(central_widget)
        
        # 创建分割器
        splitter = QSplitter(Qt.Horizontal)
        
        # 左侧：操作区域
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        
        # 表单区域
        form_group = QGroupBox('岗位信息')
        form_layout = QFormLayout()
        
        self.company_name_edit = QLineEdit()
        self.job_title_edit = QLineEdit()
        self.salary_edit = QLineEdit()
        self.job_requirements_edit = QTextEdit()
        self.job_requirements_edit.setMinimumHeight(100)
        
        # 添加更多字段
        self.location_edit = QLineEdit()
        self.experience_edit = QLineEdit()
        self.education_edit = QComboBox()
        self.education_edit.addItems(['不限', '大专', '本科', '硕士', '博士'])
        self.application_date_edit = QLineEdit()
        self.application_date_edit.setText(QDate.currentDate().toString('yyyy-MM-dd'))
        self.status_combo = QComboBox()
        self.status_combo.addItems(['未投递', '已投递', '面试中', '已录用', '已拒绝'])
        
        form_layout.addRow('企业名称:', self.company_name_edit)
        form_layout.addRow('岗位名称:', self.job_title_edit)
        form_layout.addRow('薪资范围:', self.salary_edit)
        form_layout.addRow('工作地点:', self.location_edit)
        form_layout.addRow('工作经验:', self.experience_edit)
        form_layout.addRow('学历要求:', self.education_edit)
        form_layout.addRow('投递日期:', self.application_date_edit)
        form_layout.addRow('申请状态:', self.status_combo)
        form_layout.addRow('岗位要求:', self.job_requirements_edit)
        
        form_group.setLayout(form_layout)
        
        # 按钮区域
        button_layout = QHBoxLayout()
        
        self.add_button = QPushButton('添加岗位')
        self.update_button = QPushButton('更新岗位')
        self.delete_button = QPushButton('删除岗位')
        self.clear_button = QPushButton('清空表单')
        
        # 设置按钮样式
        self.add_button.setStyleSheet('background-color: #4CAF50; color: white;')
        self.update_button.setStyleSheet('background-color: #2196F3; color: white;')
        self.delete_button.setStyleSheet('background-color: #f44336; color: white;')
        self.clear_button.setStyleSheet('background-color: #9E9E9E; color: white;')
        
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        
        # 搜索区域
        search_group = QGroupBox('搜索筛选')
        search_layout = QHBoxLayout()
        
        self.search_field = QComboBox()
        self.search_field.addItems(['企业名称', '岗位名称', '工作地点', '薪资范围'])
        self.search_value = QLineEdit()
        self.search_value.setPlaceholderText('输入搜索内容...')
        self.search_button = QPushButton('搜索')
        self.reset_search_button = QPushButton('重置搜索')
        
        search_layout.addWidget(QLabel('搜索字段:'))
        search_layout.addWidget(self.search_field)
        search_layout.addWidget(QLabel('搜索内容:'))
        search_layout.addWidget(self.search_value)
        search_layout.addWidget(self.search_button)
        search_layout.addWidget(self.reset_search_button)
        
        search_group.setLayout(search_layout)
        
        # 将各组件添加到左侧布局
        left_layout.addWidget(form_group)
        left_layout.addLayout(button_layout)
        left_layout.addWidget(search_group)
        left_layout.addStretch()
        
        # 右侧：表格显示区域
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        
        table_label = QLabel('岗位列表')
        font = QFont()
        font.setPointSize(14)
        font.setBold(True)
        table_label.setFont(font)
        
        # 创建表格
        self.job_table = QTableWidget()
        self.job_table.setColumnCount(9)
        self.job_table.setHorizontalHeaderLabels(['ID', '企业名称', '岗位名称', '薪资范围', '工作地点', 
                                                '工作经验', '学历要求', '投递日期', '申请状态'])
        
        # 设置表格属性
        self.job_table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.job_table.setSelectionBehavior(QTableWidget.SelectRows)
        self.job_table.setEditTriggers(QTableWidget.NoEditTriggers)
        
        right_layout.addWidget(table_label)
        right_layout.addWidget(self.job_table)
        
        # 添加左右面板到分割器
        splitter.addWidget(left_panel)
        splitter.addWidget(right_panel)
        splitter.setSizes([400, 800])  # 设置左右面板的初始大小比例
        
        main_layout.addWidget(splitter)
        
        # 连接信号和槽
        self.add_button.clicked.connect(self.add_job_record)
        self.update_button.clicked.connect(self.update_job_record)
        self.delete_button.clicked.connect(self.delete_job_record)
        self.clear_button.clicked.connect(self.clear_form)
        self.search_button.clicked.connect(self.search_job_records)
        self.reset_search_button.clicked.connect(self.load_job_records)
        self.job_table.cellClicked.connect(self.on_table_cell_clicked)
    
    def init_database(self):
        """初始化数据库连接和创建表"""
        try:
            # 创建数据库目录（如果不存在）
            db_dir = os.path.join(os.path.dirname(__file__), 'data')
            if not os.path.exists(db_dir):
                os.makedirs(db_dir)
            
            # 连接数据库
            db_path = os.path.join(db_dir, 'job_records.db')
            self.conn = sqlite3.connect(db_path)
            self.cursor = self.conn.cursor()
            
            # 创建表
            self.cursor.execute('''
                CREATE TABLE IF NOT EXISTS job_records (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    company_name TEXT NOT NULL,
                    job_title TEXT NOT NULL,
                    salary TEXT,
                    job_requirements TEXT,
                    location TEXT,
                    experience TEXT,
                    education TEXT,
                    application_date TEXT,
                    status TEXT
                )
            ''')
            self.conn.commit()
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'初始化数据库时出错：{str(e)}')
    
    def load_job_records(self):
        """加载所有岗位记录到表格"""
        try:
            # 只选择表格中需要显示的字段，跳过job_requirements
            self.cursor.execute('''
                SELECT id, company_name, job_title, salary, location, 
                       experience, education, application_date, status 
                FROM job_records 
                ORDER BY id ASC
            ''')
            records = self.cursor.fetchall()
            
            # 清空表格
            self.job_table.setRowCount(0)
            
            # 添加数据到表格
            for row_idx, record in enumerate(records):
                self.job_table.insertRow(row_idx)
                for col_idx, value in enumerate(record):
                    item = QTableWidgetItem(str(value) if value is not None else '')
                    # 设置单元格居中对齐
                    item.setTextAlignment(Qt.AlignCenter)
                    self.job_table.setItem(row_idx, col_idx, item)
                    
                # 根据状态设置行颜色
                status_col_idx = 8  # 状态列的索引
                status = record[status_col_idx]
                if status:
                    if status == '已录用':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#E8F5E9')))
                    elif status == '已拒绝':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#FFEBEE')))
                    elif status == '面试中':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#E3F2FD')))
        
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'加载岗位记录时出错：{str(e)}')
    
    def add_job_record(self):
        """添加新的岗位记录"""
        # 获取表单数据
        company_name = self.company_name_edit.text().strip()
        job_title = self.job_title_edit.text().strip()
        salary = self.salary_edit.text().strip()
        job_requirements = self.job_requirements_edit.toPlainText().strip()
        location = self.location_edit.text().strip()
        experience = self.experience_edit.text().strip()
        education = self.education_edit.currentText()
        application_date = self.application_date_edit.text().strip()
        status = self.status_combo.currentText()
        
        # 验证必填字段
        if not company_name or not job_title:
            QMessageBox.warning(self, '输入错误', '企业名称和岗位名称不能为空！')
            return
        
        try:
            # 插入数据
            self.cursor.execute('''
                INSERT INTO job_records (company_name, job_title, salary, job_requirements, 
                                       location, experience, education, application_date, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            ''', (company_name, job_title, salary, job_requirements, 
                  location, experience, education, application_date, status))
            self.conn.commit()
            
            QMessageBox.information(self, '成功', '岗位记录添加成功！')
            self.load_job_records()  # 重新加载表格
            self.clear_form()  # 清空表单
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'添加岗位记录时出错：{str(e)}')
    
    def update_job_record(self):
        """更新选中的岗位记录"""
        # 获取选中的行
        selected_rows = self.job_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, '选择错误', '请先选择要更新的岗位记录！')
            return
        
        # 获取选中行的ID
        row_idx = selected_rows[0].row()
        job_id = self.job_table.item(row_idx, 0).text()
        
        # 获取表单数据
        company_name = self.company_name_edit.text().strip()
        job_title = self.job_title_edit.text().strip()
        salary = self.salary_edit.text().strip()
        job_requirements = self.job_requirements_edit.toPlainText().strip()
        location = self.location_edit.text().strip()
        experience = self.experience_edit.text().strip()
        education = self.education_edit.currentText()
        application_date = self.application_date_edit.text().strip()
        status = self.status_combo.currentText()
        
        # 验证必填字段
        if not company_name or not job_title:
            QMessageBox.warning(self, '输入错误', '企业名称和岗位名称不能为空！')
            return
        
        try:
            # 更新数据
            self.cursor.execute('''
                UPDATE job_records 
                SET company_name=?, job_title=?, salary=?, job_requirements=?, 
                    location=?, experience=?, education=?, application_date=?, status=?
                WHERE id=?
            ''', (company_name, job_title, salary, job_requirements, 
                  location, experience, education, application_date, status, job_id))
            self.conn.commit()
            
            QMessageBox.information(self, '成功', '岗位记录更新成功！')
            self.load_job_records()  # 重新加载表格
            self.clear_form()  # 清空表单
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'更新岗位记录时出错：{str(e)}')
    
    def delete_job_record(self):
        """删除选中的岗位记录"""
        # 获取选中的行
        selected_rows = self.job_table.selectionModel().selectedRows()
        if not selected_rows:
            QMessageBox.warning(self, '选择错误', '请先选择要删除的岗位记录！')
            return
        
        # 确认删除
        reply = QMessageBox.question(
            self, '确认删除', '确定要删除选中的岗位记录吗？此操作不可撤销。',
            QMessageBox.Yes | QMessageBox.No, QMessageBox.No
        )
        
        if reply == QMessageBox.Yes:
            try:
                # 获取选中行的ID
                row_idx = selected_rows[0].row()
                job_id = self.job_table.item(row_idx, 0).text()
                
                # 删除数据
                self.cursor.execute('DELETE FROM job_records WHERE id=?', (job_id,))
                self.conn.commit()
                
                QMessageBox.information(self, '成功', '岗位记录删除成功！')
                self.load_job_records()  # 重新加载表格
                self.clear_form()  # 清空表单
                
            except sqlite3.Error as e:
                QMessageBox.critical(self, '数据库错误', f'删除岗位记录时出错：{str(e)}')
    
    def clear_form(self):
        """清空表单所有输入"""
        self.company_name_edit.clear()
        self.job_title_edit.clear()
        self.salary_edit.clear()
        self.job_requirements_edit.clear()
        self.location_edit.clear()
        self.experience_edit.clear()
        self.education_edit.setCurrentIndex(0)
        self.application_date_edit.setText(QDate.currentDate().toString('yyyy-MM-dd'))
        self.status_combo.setCurrentIndex(0)
        self.job_table.clearSelection()
    
    def search_job_records(self):
        """搜索岗位记录"""
        search_field = self.search_field.currentText()
        search_value = self.search_value.text().strip()
        
        if not search_value:
            QMessageBox.warning(self, '搜索错误', '请输入搜索内容！')
            return
        
        # 字段映射
        field_map = {
            '企业名称': 'company_name',
            '岗位名称': 'job_title',
            '工作地点': 'location',
            '薪资范围': 'salary'
        }
        
        try:
            # 构建查询语句，只选择表格中需要显示的字段
            query = f"""SELECT id, company_name, job_title, salary, location, 
                             experience, education, application_date, status 
                      FROM job_records 
                      WHERE {field_map[search_field]} LIKE ? 
                       ORDER BY id ASC"""
            self.cursor.execute(query, (f'%{search_value}%',))
            records = self.cursor.fetchall()
            
            # 清空表格
            self.job_table.setRowCount(0)
            
            # 添加数据到表格
            for row_idx, record in enumerate(records):
                self.job_table.insertRow(row_idx)
                for col_idx, value in enumerate(record):
                    item = QTableWidgetItem(str(value) if value is not None else '')
                    item.setTextAlignment(Qt.AlignCenter)
                    self.job_table.setItem(row_idx, col_idx, item)
                    
                # 根据状态设置行颜色
                status_col_idx = 8
                status = record[status_col_idx]
                if status:
                    if status == '已录用':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#E8F5E9')))
                    elif status == '已拒绝':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#FFEBEE')))
                    elif status == '面试中':
                        for col in range(self.job_table.columnCount()):
                            self.job_table.item(row_idx, col).setBackground(QBrush(QColor('#E3F2FD')))
            
            # 显示搜索结果数量
            self.statusBar.showMessage(f'搜索到 {len(records)} 条记录 | 作者：梁子强 | 学号：20234024')
            
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'搜索岗位记录时出错：{str(e)}')
    
    def on_table_cell_clicked(self, row, column):
        """点击表格单元格时，将数据加载到表单中"""
        # 获取选中行的数据
        job_id = self.job_table.item(row, 0).text()
        company_name = self.job_table.item(row, 1).text()
        job_title = self.job_table.item(row, 2).text()
        salary = self.job_table.item(row, 3).text() if self.job_table.item(row, 3) else ''
        location = self.job_table.item(row, 4).text() if self.job_table.item(row, 4) else ''
        experience = self.job_table.item(row, 5).text() if self.job_table.item(row, 5) else ''
        education = self.job_table.item(row, 6).text() if self.job_table.item(row, 6) else ''
        application_date = self.job_table.item(row, 7).text() if self.job_table.item(row, 7) else ''
        status = self.job_table.item(row, 8).text() if self.job_table.item(row, 8) else ''
        
        # 查询详细信息（包括岗位要求）
        try:
            self.cursor.execute('SELECT job_requirements FROM job_records WHERE id=?', (job_id,))
            result = self.cursor.fetchone()
            job_requirements = result[0] if result and result[0] else ''
            
            # 填充表单
            self.company_name_edit.setText(company_name)
            self.job_title_edit.setText(job_title)
            self.salary_edit.setText(salary)
            self.job_requirements_edit.setPlainText(job_requirements)
            self.location_edit.setText(location)
            self.experience_edit.setText(experience)
            
            # 设置下拉框
            if education in [self.education_edit.itemText(i) for i in range(self.education_edit.count())]:
                self.education_edit.setCurrentText(education)
            
            self.application_date_edit.setText(application_date)
            
            if status in [self.status_combo.itemText(i) for i in range(self.status_combo.count())]:
                self.status_combo.setCurrentText(status)
                
        except sqlite3.Error as e:
            QMessageBox.critical(self, '数据库错误', f'加载岗位详情时出错：{str(e)}')
    
    def closeEvent(self, event):
        """窗口关闭时关闭数据库连接"""
        if hasattr(self, 'conn'):
            self.conn.close()
        event.accept()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    
    # 设置应用程序样式
    app.setStyle('Fusion')
    
    # 创建主窗口并显示
    window = JobRecordSystem()
    window.show()
    
    # 运行应用程序
    sys.exit(app.exec_())