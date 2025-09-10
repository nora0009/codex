// مدير النماذج
class FormManager {
    constructor() {
        this.forms = new Map();
        this.initializeForms();
    }

    // تهيئة جميع النماذج في الصفحة
    initializeForms() {
        document.querySelectorAll('form').forEach(formElement => {
            const formId = formElement.id;
            if (formId) {
                this.forms.set(formId, new Form(formElement));
            }
        });
    }

    // الحصول على نموذج معين
    getForm(formId) {
        return this.forms.get(formId);
    }

    // التحقق من جميع النماذج
    validateAll() {
        let isValid = true;
        this.forms.forEach(form => {
            if (!form.validate()) {
                isValid = false;
            }
        });
        return isValid;
    }
}

// فئة إدارة النماذج الفردية
class Form {
    constructor(element) {
        this.element = element;
        this.submitButton = element.querySelector('button[type="submit"]');
        this.inputs = element.querySelectorAll('input, select, textarea');
        this.validators = new Map();
        
        this.setupEventListeners();
    }

    // إعداد مستمعي الأحداث
    setupEventListeners() {
        // التحقق عند الإرسال
        this.element.addEventListener('submit', (e) => {
            if (!this.validate()) {
                e.preventDefault();
                e.stopPropagation();
            }
        });

        // التحقق عند فقدان التركيز
        this.inputs.forEach(input => {
            input.addEventListener('blur', () => {
                this.validateInput(input);
            });

            input.addEventListener('input', () => {
                this.clearInputError(input);
            });
        });
    }

    // إضافة قاعدة التحقق
    addValidator(inputName, rules) {
        this.validators.set(inputName, rules);
    }

    // التحقق من صحة النموذج
    validate() {
        let isValid = true;
        
        this.inputs.forEach(input => {
            if (!this.validateInput(input)) {
                isValid = false;
            }
        });

        return isValid;
    }

    // التحقق من صحة حقل معين
    validateInput(input) {
        const inputName = input.name;
        const rules = this.validators.get(inputName);
        const value = input.value.trim();

        // التحقق من الحقول المطلوبة
        if (input.hasAttribute('required') && !value) {
            this.showInputError(input, 'هذا الحقل مطلوب');
            return false;
        }

        // تطبيق قواعد التحقق
        if (rules && value) {
            for (const rule of rules) {
                if (!this.checkRule(value, rule)) {
                    this.showInputError(input, rule.message);
                    return false;
                }
            }
        }

        // التحقق من صحة البريد الإلكتروني
        if (input.type === 'email' && value) {
            const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
            if (!emailRegex.test(value)) {
                this.showInputError(input, 'البريد الإلكتروني غير صالح');
                return false;
            }
        }

        // التحقق من طول النص
        if (input.minLength && value.length < input.minLength) {
            this.showInputError(input, `يجب أن يكون الحقل على الأقل ${input.minLength} أحرف`);
            return false;
        }

        if (input.maxLength && value.length > input.maxLength) {
            this.showInputError(input, `يجب أن يكون الحقل أقل من ${input.maxLength} أحرف`);
            return false;
        }

        this.clearInputError(input);
        return true;
    }

    // التحقق من قاعدة معينة
    checkRule(value, rule) {
        switch (rule.type) {
            case 'minLength':
                return value.length >= rule.value;
            case 'maxLength':
                return value.length <= rule.value;
            case 'pattern':
                return new RegExp(rule.value).test(value);
            case 'custom':
                return rule.validator(value);
            default:
                return true;
        }
    }

    // عرض رسالة خطأ
    showInputError(input, message) {
        input.classList.add('is-invalid');
        
        let feedback = input.nextElementSibling;
        if (!feedback || !feedback.classList.contains('invalid-feedback')) {
            feedback = document.createElement('div');
            feedback.className = 'invalid-feedback';
            input.parentNode.insertBefore(feedback, input.nextSibling);
        }
        
        feedback.textContent = message;
    }

    // مسح رسالة الخطأ
    clearInputError(input) {
        input.classList.remove('is-invalid');
        
        let feedback = input.nextElementSibling;
        if (feedback && feedback.classList.contains('invalid-feedback')) {
            feedback.remove();
        }
    }

    // مسح جميع الأخطاء
    clearErrors() {
        this.inputs.forEach(input => {
            this.clearInputError(input);
        });
    }

    // إعادة تعيين النموذج
    reset() {
        this.element.reset();
        this.clearErrors();
    }
}

// تهيئة مدير النماذج عند تحميل الصفحة
document.addEventListener('DOMContentLoaded', () => {
    window.formManager = new FormManager();
});
