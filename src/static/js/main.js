// انتظار تحميل المستند بالكامل
document.addEventListener('DOMContentLoaded', function() {
    // تهيئة جميع الأدوات المساعدة
    initializeUtilities();
    
    // تهيئة جميع النماذج
    initializeForms();
    
    // تهيئة جميع الجداول
    initializeTables();
    
    // تهيئة جميع النوافذ المنبثقة
    initializeModals();
});

// تهيئة الأدوات المساعدة
function initializeUtilities() {
    // تنسيق التواريخ
    document.querySelectorAll('.date').forEach(function(element) {
        element.textContent = formatDate(element.textContent);
    });
    
    // تنسيق الأرقام
    document.querySelectorAll('.number').forEach(function(element) {
        element.textContent = formatNumber(element.textContent);
    });
    
    // تنسيق العملات
    document.querySelectorAll('.currency').forEach(function(element) {
        element.textContent = formatCurrency(element.textContent);
    });
}

// تهيئة النماذج
function initializeForms() {
    // التحقق من صحة النماذج
    document.querySelectorAll('form').forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!validateForm(form)) {
                event.preventDefault();
                event.stopPropagation();
            }
        });
    });
    
    // التحقق من حقول الإدخال في الوقت الفعلي
    document.querySelectorAll('.form-control').forEach(function(input) {
        input.addEventListener('blur', function() {
            validateInput(input);
        });
    });
}

// تهيئة الجداول
function initializeTables() {
    // تهيئة الجداول القابلة للفرز
    document.querySelectorAll('.sortable-table').forEach(function(table) {
        initializeSortableTable(table);
    });
    
    // تهيئة الجداول القابلة للتصفية
    document.querySelectorAll('.filterable-table').forEach(function(table) {
        initializeFilterableTable(table);
    });
    
    // تهيئة الجداول القابلة للتصفح
    document.querySelectorAll('.paginated-table').forEach(function(table) {
        initializePaginatedTable(table);
    });
}

// تهيئة النوافذ المنبثقة
function initializeModals() {
    document.querySelectorAll('.modal-trigger').forEach(function(trigger) {
        trigger.addEventListener('click', function(event) {
            event.preventDefault();
            const modalId = this.getAttribute('data-modal');
            const modal = document.getElementById(modalId);
            if (modal) {
                showModal(modal);
            }
        });
    });
    
    document.querySelectorAll('.modal-close').forEach(function(closeButton) {
        closeButton.addEventListener('click', function() {
            const modal = this.closest('.modal');
            if (modal) {
                hideModal(modal);
            }
        });
    });
}

// وظائف مساعدة
function formatDate(dateString) {
    const date = new Date(dateString);
    return date.toLocaleDateString('ar-SA', {
        year: 'numeric',
        month: 'long',
        day: 'numeric'
    });
}

function formatNumber(number) {
    return new Intl.NumberFormat('ar-SA').format(number);
}

function formatCurrency(amount) {
    return new Intl.NumberFormat('ar-SA', {
        style: 'currency',
        currency: 'SAR'
    }).format(amount);
}

function validateForm(form) {
    let isValid = true;
    const inputs = form.querySelectorAll('.form-control');
    
    inputs.forEach(function(input) {
        if (!validateInput(input)) {
            isValid = false;
        }
    });
    
    return isValid;
}

function validateInput(input) {
    const value = input.value.trim();
    const type = input.type;
    const required = input.hasAttribute('required');
    const minLength = input.getAttribute('minlength');
    const maxLength = input.getAttribute('maxlength');
    
    // التحقق من الحقول المطلوبة
    if (required && !value) {
        showInputError(input, 'هذا الحقل مطلوب');
        return false;
    }
    
    // التحقق من الطول الأدنى
    if (minLength && value.length < parseInt(minLength)) {
        showInputError(input, `يجب أن يكون الحقل على الأقل ${minLength} أحرف`);
        return false;
    }
    
    // التحقق من الطول الأقصى
    if (maxLength && value.length > parseInt(maxLength)) {
        showInputError(input, `يجب أن يكون الحقل أقل من ${maxLength} أحرف`);
        return false;
    }
    
    // التحقق من البريد الإلكتروني
    if (
