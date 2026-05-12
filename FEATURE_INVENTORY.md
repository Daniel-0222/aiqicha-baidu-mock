# Feature Inventory: aiqicha.baidu.com Mock

## Required Features (P0)

### Search
- [x] Company name search
- [x] Fuzzy search / partial match
- [x] Search results with company cards
- [x] Pagination for search results
- [x] Search filters (region, industry, capital, date, status)
- [x] Search suggestions / hot keywords

### Company Detail
- [x] Basic business registration info (工商信息)
- [x] Legal representative, registered capital, establishment date
- [x] Business scope
- [x] Shareholder list (股东信息)
- [x] Key personnel list (主要人员)
- [x] External investments (对外投资)
- [x] Change records (变更记录)
- [x] Tab-based navigation between sections

### Navigation
- [x] Homepage → Search → Results → Detail flow
- [x] Search from any page (persistent search bar in header)
- [x] Back to homepage link
- [x] Breadcrumb navigation

## Important Features (P1)

### Intellectual Property
- [x] Patent list (专利)
- [x] Trademark list (商标)
- [x] Copyright / software copyright (著作权)

### Risk Information
- [x] Business risk items (经营风险)
- [x] Legal/judicial risk items (司法风险)
- [x] Risk warning badges

### Advanced Search
- [x] Filter by region (province/city)
- [x] Filter by industry category
- [x] Filter by registration capital range
- [x] Filter by establishment date range
- [x] Filter by company status (active/revoked/canceled)

## Nice-to-Have Features (P2)

### Person Search
- [x] Search by person name
- [x] Person → associated companies

### UI/UX
- [x] Responsive-ish layout
- [x] Company status badges (存续/注销/吊销)
- [x] Data tables with sorting
- [x] Loading states

## Env Support Routes (Hidden)
- [x] `/env/reset` - Reset database state
- [x] `/env/seed` - Re-seed data
- [x] `/env/state` - Get current state snapshot
