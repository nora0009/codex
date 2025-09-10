// مدير النوافذ المنبثقة
class ModalManager {
    constructor() {
        this.modals = new Map();
        this.activeModal = null;
        this.initializeModals();
    }

    // تهيئة جميع النوافذ المنبثقة في الصفحة
    initializeModals() {
        document.querySelectorAll('.modal').forEach(modalElement => {
            const modalId = modalElement.id;
            if (modalId) {
                this.modals.set(modalId, new Modal(modalElement));
            }
        });
    }

    // فتح نافذة منبثقة
    open(modalId, options = {}) {
        const modal = this.modals.get(modalId);
        if (modal) {
            modal.open(options);
            this.activeModal = modal;
        }
    }

    // إغلاق نافذة منبثقة
    close(modalId) {
        const modal = this.modals.get(modalId);
        if (modal) {
            modal.close();
            this.activeModal = null;
        }
    }

    // إغلاق جميع النوافذ المنبثقة
    closeAll() {
        this.modals.forEach(modal => modal.close());
        this.activeModal = null;
    }
}

// فئة إدارة النافذة المنبثقة الفردية
class Modal {
    constructor(element) {
        this.element = element;
        this.overlay = element.querySelector('.modal-overlay');
        this.closeButton = element.querySelector('.modal-close');
        this.body = element.querySelector('.modal-body');
        this.footer = element.querySelector('.modal-footer');
        
        this.setupEventListeners();
    }

    // إعداد مستمعي الأحداث
    setupEventListeners() {
        // إغلاق بالزر
        if (this.closeButton) {
            this.closeButton.addEventListener('click', () => this.close());
        }

        // إغلاق بالغطاء
        if (this.overlay) {
            this.overlay.addEventListener('click', () => this.close());
        }

        // إغلاق بالضغط على مفتاح الإسقاط
        document.addEventListener('keydown', (e) => {
            if (e.key === 'Escape' && this.isOpen()) {
                this.close();
            }
        });
    }

    // فتح النافذة
    open(options = {}) {
        if (this.isOpen()) return;

        // تعيين المحتوى
        if (options.content) {
            this.body.innerHTML = options.content;
        }

        // تعيين الأزرار
        if (options.buttons) {
            this.footer.innerHTML = '';
            options.buttons.forEach(button => {
                const buttonElement = document.createElement('button');
                buttonElement.textContent = button.text;
                buttonElement.className = `btn ${button.class || 'btn-secondary'}`;
                if (button.action) {
                    buttonElement.addEventListener('click', button.action);
                }
                this.footer.appendChild(buttonElement);
            });
        }

        // إظهار النافذة
        this.element.classList.add('show');
        document.body.classList.add('modal-open');
    }

    // إغلاق النافذة
    close() {
        if (!this.isOpen()) return;

        // إخفاء النافذة
        this.element.classList.remove('show');
        document.body.classList.remove('modal-open');

        // إعادة تعيين المحتوى
        this.body.innerHTML = '';
        this.footer.innerHTML = '';
    }

    // التحقق من حالة الفتح
    isOpen() {
        return this.element.classList.contains('show');
    }
}

// تهيئة مدير النوافذ المنبثقة عند تحميل الصفحة
document.addEventListener('DOMContentLoaded', () => {
    window.modalManager = new ModalManager();
});

// دوال مساعدة للتعامل مع النوافذ المنبثقة
function showModal(modalId, content = null, buttons = null) {
    window.modalManager.open(modalId, { content, buttons });
}

function hideModal(modalId) {
    window.modalManager.close(modalId);
}

function hideAllModals() {
    window.modalManager.closeAll();
}
