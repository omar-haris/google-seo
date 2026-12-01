# Loyalty program (MemberProgram)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Loyalty program (MemberProgram)
- Available AU, BR, CA, FR, DE, MX, UK, US. Nest under Organization (hasMemberProgram) on the business-policies page. Product-level benefits via UnitPriceSpecification validForMemberTier / membershipPointsEarned.
- MemberProgram required: description, hasTiers (≥1 MemberProgramTier), name; recommended url (signup).
- MemberProgramTier: hasTierBenefit (TierBenefitLoyaltyPoints → also membershipPointsEarned; TierBenefitLoyaltyPrice), name; recommended hasTierRequirement (CreditCard, MonetaryAmount min spend, UnitPriceSpecification periodic fee, Text), membershipPointsEarned (QuantitativeValue per currency unit), url.
- Merchant Center loyalty settings take precedence over markup.
