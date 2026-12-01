# Return policy (MerchantReturnPolicy under Organization via hasMerchantReturnPolicy)

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Return policy (MerchantReturnPolicy under Organization via hasMerchantReturnPolicy)
- Single policy page; product-specific non-standard policy under Offer.
- Required Option A: applicableCountry (ISO 3166-1; where product sold and returned from) + returnPolicyCategory (FiniteReturnWindow → merchantReturnDays required; NotPermitted; UnlimitedWindow). Option B: merchantReturnLink (URL to policy page, own or third-party).
- Recommended (finite/unlimited): merchantReturnDays, returnFees (FreeReturn; ReturnFeesCustomerResponsibility; ReturnShippingFees + returnShippingFeesAmount), returnMethod (ReturnAtKiosk, ReturnByMail, ReturnInStore), returnShippingFeesAmount; customerRemorseReturnFees / LabelSource / ShippingFeesAmount; itemCondition (Damaged, New, Refurbished, Used); itemDefectReturnFees / LabelSource / ShippingFeesAmount; refundType (ExchangeRefund, FullRefund, StoreCreditRefund); restockingFee (MonetaryAmount or Number = percentage); returnLabelSource (ReturnLabelCustomerResponsibility, ReturnLabelDownloadAndPrint, ReturnLabelInBox); returnPolicyCountry (where to send).
- Seasonal overrides: returnPolicySeasonalOverride (MerchantReturnPolicySeasonalOverride: returnPolicyCategory required; startDate, endDate, merchantReturnDays).
- Precedence: Content API for Shopping > Merchant Center/Search Console settings > product-level markup > organization-level markup.
