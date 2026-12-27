# CHEMfix Odoo 18 module

1. Copy `chemfix_website` into your Odoo addons folder.
2. Restart Odoo, turn on developer mode, then Apps > Update Apps List.
3. Search "CHEMfix Website" and install it. It rebrands the default website (name, logo, menu, homepage).

- Products: Website > Configuration > CHEMfix Products
- Contact form: creates a CRM opportunity and queues an email. Set up an outgoing mail server
  in Settings; recipients are in the system parameter `chemfix_website.contact_recipients`.
- Backend login: `/web/login`
