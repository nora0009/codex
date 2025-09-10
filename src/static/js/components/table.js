// مدير الجداول
class TableManager {
    constructor() {
        this.tables = new Map();
        this.initializeTables();
    }

    // تهيئة جميع الجداول في الصفحة
    initializeTables() {
        document.querySelectorAll('.data-table').forEach(tableElement => {
            const tableId = tableElement.id;
            if (tableId) {
                this.tables.set(tableId, new DataTable(tableElement));
            }
        });
    }

    // الحصول على جدول معين
    getTable(tableId) {
        return this.tables.get(tableId);
    }

    // تحديث جميع الجداول
    refreshAll() {
        this.tables.forEach(table => table.refresh());
    }
}

// فئة إدارة الجداول الفردية
class DataTable {
    constructor(element) {
        this.element = element;
        this.tbody = element.querySelector('tbody');
        this.filterInput = element.querySelector('.table-filter');
        this.sortButtons = element.querySelectorAll('.sort-button');
        this.pagination = element.querySelector('.table-pagination');
        this.currentPage = 1;
        this.itemsPerPage = 10;
        this.totalItems = 0;
        this.filteredItems = [];
        this.sortColumn = null;
        this.sortDirection = 'asc';
        
        this.setupEventListeners();
        this.loadData();
    }

    // إعداد مستمعي الأحداث
    setupEventListeners() {
        // فلترة الجدول
        if (this.filterInput) {
            this.filterInput.addEventListener('input', (e) => {
                this.filter(e.target.value);
            });
        }

        // فرز الجدول
        this.sortButtons.forEach(button => {
            button.addEventListener('click', (e) => {
                const column = e.target.dataset.column;
                this.sort(column);
            });
        });

        // التصفح
        if (this.pagination) {
            this.pagination.addEventListener('click', (e) => {
                if (e.target.classList.contains('page-link')) {
                    const page = parseInt(e.target.dataset.page);
                    this.goToPage(page);
                }
            });
        }
    }

    // تحميل البيانات
    async loadData() {
        try {
            const response = await fetch(this.element.dataset.url);
            const data = await response.json();
            this.totalItems = data.length;
            this.filteredItems = [...data];
            this.render();
        } catch (error) {
            console.error('Error loading table data:', error);
        }
    }

    // فلترة البيانات
    filter(value) {
        const searchTerm = value.toLowerCase();
        this.filteredItems = this.filteredItems.filter(item => {
            return Object.values(item).some(val => 
                String(val).toLowerCase().includes(searchTerm)
            );
        });
        this.currentPage = 1;
        this.render();
    }

    // فرز البيانات
    sort(column) {
        if (this.sortColumn === column) {
            this.sortDirection = this.sortDirection === 'asc' ? 'desc' : 'asc';
        } else {
            this.sortColumn = column;
            this.sortDirection = 'asc';
        }

        this.filteredItems.sort((a, b) => {
            const aVal = a[column];
            const bVal = b[column];
            
            if (aVal < bVal) {
                return this.sortDirection === 'asc' ? -1 : 1;
            }
            if (aVal > bVal) {
                return this.sortDirection === 'asc' ? 1 : -1;
            }
            return 0;
        });

        this.render();
    }

    // الانتقال إلى صفحة معينة
    goToPage(page) {
        this.currentPage = page;
        this.render();
    }

    // الحصول على العناصر الحالية
    getCurrentItems() {
        const startIndex = (this.currentPage - 1) * this.itemsPerPage;
        const endIndex = startIndex + this.itemsPerPage;
        return this.filteredItems.slice(startIndex, endIndex);
    }

    // حساب عدد الصفحات
    getTotalPages() {
        return Math.ceil(this.filteredItems.length / this.itemsPerPage);
    }

    // إنشاء روابط التصفح
    renderPagination() {
        if (!this.pagination) return;

        const totalPages = this.getTotalPages();
        let paginationHTML = '';

        // زر السابق
        paginationHTML += `
            <li class="page-item ${this.currentPage === 1 ? 'disabled' : ''}">
                <a class="page-link" href="#" data-page="${this.currentPage - 1}">السابق</a>
            </li>
        `;

        // روابط الصفحات
        for (let i = 1; i <= totalPages; i++) {
            paginationHTML += `
                <li class="page-item ${i === this.currentPage ? 'active' : ''}">
                    <a class="page-link" href="#" data-page="${i}">${i}</a>
                </li>
            `;
        }

        // زر التالي
        paginationHTML += `
            <li class="page-item ${this.currentPage === totalPages ? 'disabled' : ''}">
                <a class="page-link" href="#" data-page="${this.currentPage + 1}">التالي</a>
            </li>
        `;

        this.pagination.innerHTML = paginationHTML;
    }

    // عرض البيانات
    render() {
        const currentItems = this.getCurrentItems();
        let tableHTML = '';

        currentItems.forEach(item => {
            tableHTML += '<tr>';
            Object.values(item).forEach(value => {
                tableHTML += `<td>${value}</td>`;
            });
            tableHTML += '</tr>';
        });

        this.tbody.innerHTML = tableHTML;
        this.renderPagination();
    }

    // تحديث البيانات
    refresh() {
        this.currentPage = 1;
        this.loadData();
    }
}

// تهيئة مدير الجداول عند تحميل الصفحة
document.addEventListener('DOMContentLoaded', () => {
    window.tableManager = new TableManager();
});
