from odoo import models, fields


class VanBanDi(models.Model):
    _name = 'van_ban.di'
    _description = 'Văn bản đi'
    _rec_name = 'ten_van_ban'

    so_van_ban = fields.Char(
        string="Số văn bản",
        required=True
    )

    ten_van_ban = fields.Char(
        string="Tên văn bản",
        required=True
    )

    loai_van_ban_id = fields.Many2one(
        'van_ban.loai',
        string="Loại văn bản"
    )

    ngay_ban_hanh = fields.Date(
        string="Ngày ban hành",
        default=fields.Date.today
    )

    nguoi_ky = fields.Char(string="Người ký")

    don_vi_nhan = fields.Char(string="Đơn vị nhận")

    trang_thai = fields.Selection([
        ('draft', 'Dự thảo'),
        ('signed', 'Đã ký'),
        ('sent', 'Đã phát hành')
    ], string="Trạng thái", default='draft')

    file_dinh_kem = fields.Binary(string="File đính kèm")
    file_name = fields.Char(string="Tên file")

    ghi_chu = fields.Text(string="Ghi chú")
