from alembic import op
import sqlalchemy as sa

def upgrade():
    # جدول المستخدمين
    op.create_table('users',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('username', sa.String(64), nullable=False),
        sa.Column('email', sa.String(120), nullable=False),
        sa.Column('password_hash', sa.String(128), nullable=False),
        sa.Column('role', sa.String(20), nullable=False, server_default='investigator'),
        sa.Column('full_name', sa.String(120), nullable=False),
        sa.Column('badge_number', sa.String(20), nullable=False),
        sa.Column('department', sa.String(64), nullable=False),
        sa.Column('rank', sa.String(64), nullable=False),
        sa.Column('is_active', sa.Boolean(), nullable=False, server_default='true'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.Column('last_login', sa.DateTime(), nullable=True),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('username'),
        sa.UniqueConstraint('email'),
        sa.UniqueConstraint('badge_number')
    )
    
    # جدول القضايا
    op.create_table('cases',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_number', sa.String(50), nullable=False),
        sa.Column('title', sa.String(200), nullable=False),
        sa.Column('description', sa.Text(), nullable=True),
        sa.Column('status', sa.String(20), nullable=False, server_default='open'),
        sa.Column('priority', sa.String(20), nullable=False, server_default='medium'),
        sa.Column('date_opened', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.Column('date_closed', sa.DateTime(), nullable=True),
        sa.Column('location', sa.String(200), nullable=True),
        sa.Column('jurisdiction', sa.String(100), nullable=True),
        sa.Column('department', sa.String(100), nullable=True),
        sa.Column('investigator_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['investigator_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('case_number')
    )
    
    # جدول المتهمين
    op.create_table('suspects',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('name', sa.String(100), nullable=False),
        sa.Column('alias', sa.String(100), nullable=True),
        sa.Column('date_of_birth', sa.Date(), nullable=True),
        sa.Column('place_of_birth', sa.String(100), nullable=True),
        sa.Column('nationality', sa.String(50), nullable=True),
        sa.Column('id_number', sa.String(50), nullable=True),
        sa.Column('address', sa.String(200), nullable=True),
        sa.Column('phone', sa.String(20), nullable=True),
        sa.Column('email', sa.String(120), nullable=True),
        sa.Column('status', sa.String(20), nullable=False, server_default='person_of_interest'),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('photo_path', sa.String(200), nullable=True),
        sa.Column('case_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    
    # جدول الأدلة
    op.create_table('evidence',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('evidence_number', sa.String(50), nullable=False),
        sa.Column('type', sa.String(20), nullable=False, server_default='physical'),
        sa.Column('description', sa.Text(), nullable=False),
        sa.Column('location_found', sa.String(200), nullable=False),
        sa.Column('date_found', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.Column('chain_of_custody', sa.Text(), nullable=True),
        sa.Column('storage_location', sa.String(200), nullable=False),
        sa.Column('photo_path', sa.String(200), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('case_id', sa.Integer(), nullable=True),
        sa.Column('suspect_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['suspect_id'], ['suspects.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('evidence_number')
    )
    
    # جدول التقارير
    op.create_table('reports',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('case_id', sa.Integer(), nullable=True),
        sa.Column('author_id', sa.Integer(), nullable=False),
        sa.Column('report_type', sa.String(20), nullable=False, server_default='investigative'),
        sa.Column('title', sa.String(200), nullable=False),
        sa.Column('content', sa.Text(), nullable=False),
        sa.Column('date_created', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.Column('last_updated', sa.DateTime(), nullable=True),
        sa.ForeignKeyConstraint(['case_id'], ['cases.id'], ondelete='SET NULL'),
        sa.ForeignKeyConstraint(['author_id'], ['users.id'], ondelete='SET NULL'),
        sa.PrimaryKeyConstraint('id')
    )
    
    # جدول الإعدادات
    op.create_table('system_settings',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('setting_key', sa.String(100), nullable=False),
        sa.Column('setting_value', sa.Text(), nullable=True),
        sa.Column('description', sa.String(200), nullable=True),
        sa.Column('last_updated', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.PrimaryKeyConstraint('id'),
        sa.UniqueConstraint('setting_key')
    )

def downgrade():
    # حذف الجداول بالترتيب العكسي
    op.drop_table('system_settings')
    op.drop_table('reports')
    op.drop_table('evidence')
    op.drop_table('suspects')
    op.drop_table('cases')
    op.drop_table('users')
