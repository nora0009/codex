from alembic import op
import sqlalchemy as sa

def upgrade():
    # إضافة عمود ملاحظات إلى جدول القضايا
    op.add_column('cases', sa.Column('notes', sa.Text(), nullable=True))
    
    # إضافة عمود الموقع إلى جدول الأدلة
    op.add_column('evidence', sa.Column('location_found', sa.String(200), nullable=False))
    
    # إضافة عمود حالة الأدلة
    op.add_column('evidence', sa.Column('status', sa.String(20), nullable=False, server_default='active'))
    
    # إضافة عمود نوع التقرير
    op.add_column('reports', sa.Column('report_type', sa.String(20), nullable=False, server_default='investigative'))
    
    # إضافة جدول الإشعارات
    op.create_table('notifications',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('message', sa.Text(), nullable=False),
        sa.Column('type', sa.String(20), nullable=False, server_default='info'),
        sa.Column('is_read', sa.Boolean(), nullable=False, server_default='false'),
        sa.Column('created_at', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.ForeignKeyConstraint(['user_id'], ['users.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )
    
    # إضافة جدول المرفقات
    op.create_table('attachments',
        sa.Column('id', sa.Integer(), nullable=False),
        sa.Column('filename', sa.String(200), nullable=False),
        sa.Column('path', sa.String(200), nullable=False),
        sa.Column('size', sa.Integer(), nullable=False),
        sa.Column('content_type', sa.String(100), nullable=False),
        sa.Column('uploaded_at', sa.DateTime(), nullable=False, server_default=sa.func.current_timestamp()),
        sa.Column('report_id', sa.Integer(), nullable=True),
        sa.Column('evidence_id', sa.Integer(), nullable=True),
        sa.ForeignKeyConstraint(['report_id'], ['reports.id'], ondelete='CASCADE'),
        sa.ForeignKeyConstraint(['evidence_id'], ['evidence.id'], ondelete='CASCADE'),
        sa.PrimaryKeyConstraint('id')
    )

def downgrade():
    # حذف الجداول بالترتيب العكسي
    op.drop_table('attachments')
    op.drop_table('notifications')
    
    # حذف الأعمدة
    op.drop_column('reports', 'report_type')
    op.drop_column('evidence', 'status')
    op.drop_column('evidence', 'location_found')
    op.drop_column('cases', 'notes')
