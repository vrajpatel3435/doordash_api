import json
import re
import html
import random
import unicodedata
# from random_user_agent.user_agent import UserAgent
# from random_user_agent.params import SoftwareName, OperatingSystem
CLEANER = re.compile('<.*?>|&([a-z0-9]+|#x[0-9]{1,6}|#x[0-9a-f]{1,6});|[\t\n\r]')
def text_cleaner(input_):
    if not input_:
        return input_
    try:
        if isinstance(input_, (int, float)):
            return input_
        elif isinstance(input_, str):
            text_str = re.sub('[\t\n\r\s]+', ' ', input_)
            encoded_text = text_str.encode('utf-8', 'ignore').decode('utf-8')
            decoded_html = html.unescape(encoded_text)
            cleaned_text = re.sub(CLEANER, ' ', decoded_html)
            final_text = unicodedata.normalize('NFKD', cleaned_text)
            return final_text.strip()
        elif isinstance(input_, list):
            return [j for i in input_ if (j := text_cleaner(i))]
        elif isinstance(input_, dict):
            return {text_cleaner(k): text_cleaner(v) for k, v in input_.items()}
        else:
            print(f'Unsupported data type: {type(input_)}')
            return input_
    except Exception as e:
        print(f'Error in text_cleaner: {e}.')
        return input_
import requests
token1 = 'fbe4739312bc4084a5666458593df1489e5d60a8350'
proxyModeUrl = f"http://{token1}:@proxy.scrape.do:8080"
proxy11 = {
    "http": proxyModeUrl,
    "https": proxyModeUrl,
}
def get_main_detail(restaurant_id, menuId=None):
    det_url = "https://www.doordash.com/graphql/storepageFeed?operation=storepageFeed"
    payload = json.dumps({
        "operationName": "storepageFeed",
        "variables": {
            "storeId": restaurant_id,
            "menuId": menuId,
            "isMerchantPreview": False,
            "fulfillmentType": "Delivery",
            "cursor": None,
            "scheduledTime": None,
            "entryPoint": "External"
        },
        "query": "query storepageFeed($storeId: ID!, $menuId: ID, $isMerchantPreview: Boolean, $fulfillmentType: FulfillmentType, $cursor: String, $menuSurfaceArea: MenuSurfaceArea, $scheduledTime: String, $scheduledMinTimeUtc: String, $scheduledMaxTimeUtc: String, $entryPoint: StoreEntryPoint) {\n  storepageFeed(\n    storeId: $storeId\n    menuId: $menuId\n    isMerchantPreview: $isMerchantPreview\n    fulfillmentType: $fulfillmentType\n    cursor: $cursor\n    menuSurfaceArea: $menuSurfaceArea\n    scheduledTime: $scheduledTime\n    scheduledMinTimeUtc: $scheduledMinTimeUtc\n    scheduledMaxTimeUtc: $scheduledMaxTimeUtc\n    entryPoint: $entryPoint\n  ) {\n    storeHeader {\n      id\n      name\n      description\n      timezone\n      priceRange\n      priceRangeDisplayString\n      offersDelivery\n      offersPickup\n      offersGroupOrder\n      offersCatering\n      offersPackageReturns\n      offersSameStoreCatering\n      isConvenience\n      isDashpassPartner\n      isShippingOnly\n      showGiftEntry\n      photoCountText\n      additionalHeaderImages {\n        url\n        photoUuid\n        __typename\n      }\n      address {\n        lat\n        lng\n        city\n        state\n        street\n        displayAddress\n        cityLink\n        countryShortname\n        __typename\n      }\n      business {\n        id\n        name\n        link\n        differentialPricingEnabled\n        __typename\n      }\n      businessTags {\n        name\n        link\n        __typename\n      }\n      deliveryFeeLayout {\n        title\n        subtitle\n        isSurging\n        displayDeliveryFee\n        shouldUseDiscountedFee\n        pricingDisclosureInfo\n        shouldHideDeliveryFeeTooltip\n        discountedFeeLayout {\n          title\n          titleColor\n          subtitle\n          subtitleColor\n          strikethroughText\n          strikethroughTextColor\n          icon {\n            name\n            color\n            size\n            __typename\n          }\n          __typename\n        }\n        titleUpsellLayout {\n          title\n          titleColor\n          icon {\n            name\n            color\n            size\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      deliveryTimeLayout {\n        title\n        subtitle\n        tooltip {\n          title\n          description\n          __typename\n        }\n        titleStyle\n        titleIcon {\n          name\n          color\n          __typename\n        }\n        button {\n          ...ConfigurableButtonFragment\n          __typename\n        }\n        __typename\n      }\n      pickupTimeLayout {\n        title\n        subtitle\n        tooltip {\n          title\n          description\n          __typename\n        }\n        titleStyle\n        button {\n          ...ConfigurableButtonFragment\n          __typename\n        }\n        __typename\n      }\n      deliveryFeeTooltip {\n        title\n        description\n        additionalSections {\n          title\n          description\n          bulletDescriptions\n          attributedTitle {\n            title\n            subtitle\n            strikethroughText\n            logo\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      pricingNFeesLayouts {\n        title\n        subtitle\n        strikethroughText\n        __typename\n      }\n      storeTagsList {\n        type\n        name\n        custom\n        __typename\n      }\n      coverImgUrl\n      coverSquareImgUrl\n      businessHeaderImgUrl\n      ratings {\n        numRatings\n        numRatingsDisplayString\n        averageRating\n        isNewlyAdded\n        __typename\n      }\n      savelists {\n        id\n        __typename\n      }\n      distanceFromConsumer {\n        value\n        label\n        __typename\n      }\n      enableSwitchToPickup\n      asapStatus {\n        ...OperatingStatusFragment\n        __typename\n      }\n      asapPickupStatus {\n        ...OperatingStatusFragment\n        __typename\n      }\n      status {\n        delivery {\n          isAvailable\n          minutes\n          displayUnavailableStatus\n          unavailableReason\n          isTooFarFromConsumer\n          isStoreInactive\n          __typename\n        }\n        pickup {\n          isAvailable\n          minutes\n          displayUnavailableStatus\n          unavailableReason\n          isStoreInactive\n          __typename\n        }\n        __typename\n      }\n      currency\n      storeBio\n      travelTime {\n        value\n        type\n        __typename\n      }\n      distanceBasedPricingLayout {\n        ...DistanceBasedPricingLayoutFragment\n        __typename\n      }\n      pickupFeeMessageLayout {\n        title\n        subtitle\n        iconUrl\n        actionUrl\n        tooltip {\n          title\n          description\n          buttons {\n            text\n            action\n            __typename\n          }\n          additionalSections {\n            title\n            description\n            bulletDescriptions\n            attributedTitle {\n              title\n              subtitle\n              __typename\n            }\n            __typename\n          }\n          __typename\n        }\n        logo\n        __typename\n      }\n      serviceFeeLayout {\n        ...ServiceFeeLayoutFragment\n        __typename\n      }\n      liquorLicenseLayout {\n        title\n        actionUrl\n        __typename\n      }\n      fulfillmentToggleLayout {\n        firstFulfillmentLayout {\n          subtitle\n          __typename\n        }\n        secondFulfillmentLayout {\n          subtitle\n          __typename\n        }\n        __typename\n      }\n      pricingDisclosureLayout {\n        ...PricingDisclosureLayoutFragment\n        __typename\n      }\n      benefitLayoutsList {\n        ...BenefitLayoutsListFragment\n        __typename\n      }\n      idealGroupSizeMessageLayout {\n        title\n        tooltip {\n          description\n          __typename\n        }\n        __typename\n      }\n      orderQualityMetadata {\n        idealGroupSize\n        highQualitySubtotalThreshold\n        __typename\n      }\n      __typename\n    }\n    footer {\n      ...StoreFooterFragment\n      __typename\n    }\n    mxInfo {\n      ...MxInfoFragment\n      __typename\n    }\n    banners {\n      pickup {\n        id\n        title\n        text\n        __typename\n      }\n      catering {\n        id\n        text\n        __typename\n      }\n      mpCatering {\n        id\n        title\n        text\n        __typename\n      }\n      demandGen {\n        id\n        title\n        text\n        modals {\n          type\n          modalKey\n          modalInfo {\n            title\n            description\n            buttonsList {\n              text\n              action\n              __typename\n            }\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      demandTest {\n        id\n        title\n        text\n        modals {\n          type\n          modalKey\n          modalInfo {\n            title\n            description\n            buttonsList {\n              text\n              action\n              __typename\n            }\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      shipAnywhere {\n        ...ShipAnywhereBannerFragment\n        __typename\n      }\n      dashpassGated {\n        id\n        title\n        text\n        button {\n          text\n          type\n          metadata\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    carousels {\n      id\n      type\n      name\n      description\n      items {\n        id\n        name\n        description\n        displayPrice\n        displayStrikethroughPrice\n        imgUrl\n        dynamicLabelDisplayString\n        calloutDisplayString\n        ratingDisplayString\n        nextCursor\n        orderItemId\n        secondaryCallout {\n          text\n          __typename\n        }\n        dietaryTagsList {\n          type\n          abbreviatedTagDisplayString\n          fullTagDisplayString\n          __typename\n        }\n        reorderCartId\n        reorderUuid\n        unitAmount\n        currency\n        specialInstructions\n        quickAddContext {\n          ...QuickAddContextFragment\n          __typename\n        }\n        badges {\n          title\n          titleColor\n          backgroundColor\n          icon {\n            color\n            name\n            size\n            __typename\n          }\n          badge {\n            ...BadgeFragment\n            __typename\n          }\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    menuBook {\n      id\n      name\n      displayOpenHours\n      menuCategories {\n        id\n        name\n        numItems\n        next {\n          anchor\n          cursor\n          __typename\n        }\n        __typename\n      }\n      menuList {\n        id\n        name\n        displayOpenHours\n        __typename\n      }\n      __typename\n    }\n    itemLists {\n      id\n      name\n      description\n      callout {\n        ...MenuCalloutFragment\n        __typename\n      }\n      footer {\n        ...MenuCalloutFragment\n        __typename\n      }\n      items {\n        ...ItemListItemFragment\n        __typename\n      }\n      itemCategoryTabs {\n        id\n        name\n        items {\n          ...ItemListItemFragment\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    disclaimersList {\n      id\n      text\n      __typename\n    }\n    reviewPreview {\n      ...ReviewPreviewFragment\n      __typename\n    }\n    popupContent {\n      id\n      type\n      title\n      message\n      acceptButtonText\n      dismissButtonText\n      metadataList {\n        key\n        value\n        __typename\n      }\n      bulletCopyList\n      showOnce\n      __typename\n    }\n    legallyRequiredPopups {\n      id\n      type\n      title\n      message\n      acceptButtonText\n      dismissButtonText\n      dismissButtonPopup {\n        id\n        type\n        title\n        message\n        acceptButtonText\n        dismissButtonText\n        __typename\n      }\n      metadataList {\n        key\n        value\n        __typename\n      }\n      bulletCopyList\n      showOnce\n      __typename\n    }\n    cateringDetails {\n      ...CateringDetailsFragment\n      __typename\n    }\n    bundling {\n      ...BundlingFragment\n      __typename\n    }\n    experiments {\n      isLoggedOutStorePageEnabled\n      isSeoTrafficFloatingViewCart\n      __typename\n    }\n    welcomeBackModule {\n      data {\n        messageLayout {\n          title\n          titleColor\n          subtitle\n          subtitleColor\n          subtitleCallouts {\n            segments {\n              type\n              text {\n                displayString\n                textColor\n                textStyle\n                __typename\n              }\n              icon {\n                type\n                color\n                __typename\n              }\n              __typename\n            }\n            __typename\n          }\n          __typename\n        }\n        profileImage {\n          url\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n}\n\nfragment QuickAddContextFragment on QuickAddContext {\n  isEligible\n  price {\n    currency\n    decimalPlaces\n    displayString\n    sign\n    symbol\n    unitAmount\n    __typename\n  }\n  nestedOptions\n  specialInstructions\n  defaultQuantity\n  __typename\n}\n\nfragment BundlingFragment on StoreBundlingContent {\n  mixAndMatchBanner {\n    ...BundlingMixAndMatchBannerFragment\n    __typename\n  }\n  siblingStoreMenuBooks {\n    ...BundlingSiblingMenuBookFragment\n    __typename\n  }\n  siblingStoreItemLists {\n    ...BundlingSiblingItemListFragment\n    __typename\n  }\n  __typename\n}\n\nfragment BundlingMixAndMatchBannerFragment on MixAndMatchBanner {\n  id\n  title\n  subtitle\n  stores {\n    id\n    name\n    imageUrl\n    anchor\n    __typename\n  }\n  __typename\n}\n\nfragment BundlingSiblingMenuBookFragment on MenuBook {\n  id\n  name\n  description\n  imageUrl\n  menuCategories {\n    id\n    name\n    numItems\n    next {\n      anchor\n      cursor\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment BundlingSiblingItemListFragment on MenuPageItemList {\n  id\n  name\n  description\n  items {\n    id\n    name\n    description\n    displayPrice\n    imageUrl\n    dynamicLabelDisplayString\n    calloutDisplayString\n    secondaryCallout {\n      logo\n      text\n      __typename\n    }\n    quickAddContext {\n      ...QuickAddContextFragment\n      __typename\n    }\n    dietaryTagsList {\n      type\n      abbreviatedTagDisplayString\n      fullTagDisplayString\n      __typename\n    }\n    nextCursor\n    ratingDisplayString\n    storeId\n    overrideNavigateUrl\n    displayStrikethroughPrice\n    servingSizeDisplayString\n    badges {\n      title\n      titleColor\n      backgroundColor\n      icon {\n        color\n        name\n        size\n        __typename\n      }\n      badge {\n        ...BadgeFragment\n        __typename\n      }\n      __typename\n    }\n    minLeadTime\n    __typename\n  }\n  __typename\n}\n\nfragment BadgeFragment on Badge {\n  isDashpass\n  type\n  text\n  backgroundColor\n  styleType\n  dlsTagSize\n  dlsTextStyle\n  dlsTagStyle\n  dlsTagType\n  placement\n  leadingIcon\n  leadingIconSize\n  trailingIcon\n  trailingIconSize\n  endTime\n  __typename\n}\n\nfragment OperatingStatusFragment on AsapStatus {\n  unavailableStatus\n  displayUnavailableStatus\n  unavailableReason\n  displayUnavailableReason {\n    title\n    subtitle\n    __typename\n  }\n  unavailableReasonStyling {\n    foregroundColor\n    backgroundColor\n    __typename\n  }\n  isAvailable\n  unavailableReasonKeysList\n  numMinutesUntilClose\n  operatingSummaryLayout {\n    title\n    titleColor\n    subtitle\n    subtitleColor\n    buttons {\n      ...ConfigurableButtonFragment\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment ConfigurableButtonFragment on ConfigurableButton {\n  text\n  type\n  actionUrl\n  metadata\n  alignment\n  __typename\n}\n\nfragment ReviewPreviewFragment on ReviewPreview {\n  maxNumStars\n  consumerReviewData {\n    avgRating\n    numRatings\n    numRatingsDisplayString\n    insufficientRatings\n    numReviews\n    numReviewsDisplayString\n    consumerReviews {\n      consumerReviewUuid\n      reviewerDisplayName\n      starRating\n      reviewedAt\n      reviewText\n      markedUpReviewText\n      isVerified\n      experience\n      reviewSource\n      taggedItems {\n        id\n        name\n        __typename\n      }\n      items {\n        id\n        name\n        __typename\n      }\n      consumerReviewSource\n      reviewerData {\n        id\n        creatorProfileUri\n        displayName\n        description\n        profileImage {\n          url\n          __typename\n        }\n        isVerified\n        categoryHighlightTag\n        __typename\n      }\n      reviewPhotoDetails {\n        ...UgcPhotoDetailsFragment\n        __typename\n      }\n      photoCountDisplayString\n      __typename\n    }\n    googleReviewData {\n      avgRating\n      numRatings\n      numRatingsDisplayString\n      __typename\n    }\n    starsRatingCount {\n      starsRating\n      ratingCount\n      __typename\n    }\n    themeMentions {\n      themeLabel\n      themeLabelDisplayString\n      themeMentionCount\n      themeSentiment\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment UgcPhotoDetailsFragment on PhotoDetails {\n  title\n  subtitle\n  photoUuid\n  photoUrl\n  submissionTimeDisplayString\n  createdAt\n  reviewerData {\n    displayName\n    profileImage {\n      url\n      __typename\n    }\n    __typename\n  }\n  photoTaggedItems {\n    itemId\n    itemIdStr\n    itemName\n    price {\n      currency\n      displayString\n      decimalPlaces\n      unitAmount\n      sign\n      symbol\n      __typename\n    }\n    image {\n      url\n      __typename\n    }\n    categoryName\n    __typename\n  }\n  __typename\n}\n\nfragment MenuCalloutFragment on MessageLayout {\n  title\n  titleColor\n  subtitle\n  iconUrl\n  actionUrl\n  buttons {\n    text\n    type\n    actionUrl\n    metadata\n    alignment\n    __typename\n  }\n  __typename\n}\n\nfragment CateringDetailsFragment on CateringDetailsDM {\n  id\n  data {\n    orderTimeInAdvance {\n      title\n      subtitle\n      __typename\n    }\n    cancelOrderTimeInAdvance {\n      title\n      subtitle\n      __typename\n    }\n    deliveryFee {\n      title\n      subtitle\n      __typename\n    }\n    minOrderSize {\n      title\n      subtitle\n      __typename\n    }\n    header {\n      title\n      subtitle\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment DistanceBasedPricingLayoutFragment on MessageLayout {\n  title\n  titleColor\n  subtitle\n  subtitleColor\n  iconUrl\n  actionUrl\n  strikethroughText\n  strikethroughTextColor\n  tooltip {\n    title\n    description\n    buttons {\n      text\n      action\n      __typename\n    }\n    image {\n      url\n      photoUuid\n      __typename\n    }\n    additionalSections {\n      attributedTitle {\n        title\n        titleColor\n        icon {\n          name\n          color\n          size\n          __typename\n        }\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  icon {\n    name\n    color\n    size\n    __typename\n  }\n  backgroundColor\n  badge {\n    text\n    type\n    backgroundColor\n    endTime\n    dlsTagStyle\n    dlsTagSize\n    dlsTagType\n    __typename\n  }\n  __typename\n}\n\nfragment PricingDisclosureLayoutFragment on MessageLayout {\n  title\n  subtitle\n  tooltip {\n    title\n    bulletDescriptions\n    __typename\n  }\n  __typename\n}\n\nfragment ServiceFeeLayoutFragment on MessageLayout {\n  title\n  subtitle\n  iconUrl\n  actionUrl\n  tooltip {\n    title\n    description\n    buttons {\n      text\n      action\n      __typename\n    }\n    banners {\n      title\n      titleLogo\n      description\n      buttons {\n        text\n        action\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  __typename\n}\n\nfragment ShipAnywhereBannerFragment on StoreBannerContent {\n  id\n  title\n  text\n  modals {\n    type\n    modalKey\n    modalInfo {\n      title\n      description\n      buttonsList {\n        text\n        action\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  popup {\n    title\n    dismissButtonText\n    bulletCopyList\n    __typename\n  }\n  __typename\n}\n\nfragment ItemListItemFragment on MenuPageItem {\n  id\n  name\n  description\n  displayPrice\n  displayStrikethroughPrice\n  imageUrl\n  dietaryTagsList {\n    type\n    abbreviatedTagDisplayString\n    fullTagDisplayString\n    __typename\n  }\n  dynamicLabelDisplayString\n  calloutDisplayString\n  secondaryCallout {\n    logo\n    text\n    __typename\n  }\n  quickAddContext {\n    ...QuickAddContextFragment\n    __typename\n  }\n  nextCursor\n  ratingDisplayString\n  servingSizeDisplayString\n  storeId\n  overrideNavigateUrl\n  badges {\n    title\n    titleColor\n    backgroundColor\n    icon {\n      color\n      name\n      size\n      __typename\n    }\n    badge {\n      ...BadgeFragment\n      __typename\n    }\n    __typename\n  }\n  minLeadTime\n  __typename\n}\n\nfragment StoreFooterFragment on StoreFooterDm {\n  id\n  type\n  sortOrder\n  data {\n    dashpassPreviewFooter {\n      enabledMessage\n      disabledMessage\n      __typename\n    }\n    __typename\n  }\n  version\n  __typename\n}\n\nfragment MxInfoFragment on MxInfoData {\n  website\n  phoneno\n  address {\n    lat\n    lng\n    street\n    city\n    displayAddress\n    state\n    cityLink\n    countryShortname\n    __typename\n  }\n  operationInfo {\n    operationStatusInfo {\n      description\n      operationStatus\n      __typename\n    }\n    storeOperationHourInfo {\n      description\n      operationSchedule {\n        dayOfWeek\n        timeSlotList\n        __typename\n      }\n      __typename\n    }\n    doordashOperationHourInfo {\n      description\n      operationSchedule {\n        dayOfWeek\n        timeSlotList\n        __typename\n      }\n      __typename\n    }\n    __typename\n  }\n  dayOfWeek\n  __typename\n}\n\nfragment BenefitLayoutsListFragment on MessageLayout {\n  title\n  titleColor\n  subtitle\n  subtitleColor\n  iconUrl\n  actionUrl\n  tooltip {\n    title\n    description\n    buttons {\n      text\n      action\n      __typename\n    }\n    image {\n      url\n      photoUuid\n      __typename\n    }\n    __typename\n  }\n  icon {\n    name\n    color\n    size\n    __typename\n  }\n  backgroundColor\n  badge {\n    text\n    type\n    backgroundColor\n    endTime\n    dlsTagStyle\n    dlsTagSize\n    dlsTagType\n    __typename\n  }\n  buttons {\n    text\n    metadata\n    __typename\n  }\n  __typename\n}\n"
    })
    headers = {
        'Accept': '*/*',
        'Apollographql-Client-Name': '@doordash/app-consumer-production-ssr-client',
        'Apollographql-Client-Version': '3.0',
        'Content-Length': f'{len(payload)}',
        'Content-Type': 'application/json',
        'Origin': 'https://www.doordash.com',
        'X-Channel-Id': 'marketplace',
        'X-Csrftoken': 'X-Experience-Id:doordash'
    }
    response = None
    for retry_ in range(10):
        headers['User-Agent'] = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/142.0.0.0 Safari/537.36"
        response = requests.post(url=det_url, headers=headers, data=payload, proxies=proxy11,verify=False)
        return response

def get_menu_details(url_main):
    print(url_main)
    global resp_json, proxy
    # proxy = get_scrape_do()
    resp_json = {'status': 503, 'results': [], 'error': '', 'proxy_used': 0}
    if 'https://www.doordash.com/store/' not in url_main:
        mainurls=url_main
        resp_json['error'] = f'url is not proper. Restaurant URl will start with https://www.doordash.com/store/. You are trying with {url_main}. Please use proper url.'
        resp_json['status'] = 400
        return resp_json
    try:
        rest_ip_id = url_main.replace('https://www.doordash.com/store/', '').split('/')[0].split('-')[-1]
    except:
        resp_json['error'] = f'url is not proper. Restaurant URl will start with https://www.doordash.com/store/. You are trying with {url_main}. Please use proper url.'
        resp_json['status'] = 400
        return resp_json
    response = get_main_detail(restaurant_id=rest_ip_id)
    if response and response.status_code == 200:
        try:
            jsondata_raw = json.loads(response.text)
            json_final = None
            if jsondata_raw.get('data', {}).get('storepageFeed'):
                json_final = jsondata_raw['data']['storepageFeed']['storeHeader']
                json_finaltime = jsondata_raw['data']['storepageFeed']
            if json_final:
                restaurant_id = json_final["id"]
                schedule_date = json_finaltime['mxInfo']['operationInfo']['storeOperationHourInfo']['operationSchedule']
                schedule = {}
                for day_ in schedule_date:
                    schedule[day_['dayOfWeek'].capitalize()] = day_['timeSlotList'] if day_['timeSlotList'] else ['Closed']
                rest = {
                    "restaurant_name": json_final.get("name", ""),
                    "address": json_final.get("address", {}).get("displayAddress", ""),
                    "city": json_final.get("address", {}).get("city", ""),
                    "state": json_final.get("address", {}).get("state", ""),
                    "country": json_final.get("address", {}).get("countryShortname", ""),
                    "latitude": json_final.get("address", {}).get("lat", ""),
                    "longitude": json_final.get("address", {}).get("lng", ""),
                    "telephone": json_finaltime.get("mxInfophoneno", {}).get("phoneno",""),
                    "rating_value": json_final.get("ratings", {}).get("averageRating", ""),
                    "review_count": json_final.get("ratings", {}).get("numRatings", ""),
                    "cuisines": json_final.get("description", ""),
                    "priceIndicator": json_final.get("priceRangeDisplayString", ""),
                    "operation_hours": schedule,
                    "restaurant_image": json_final.get("businessHeaderImgUrl", ""),
                }
                original_type_id = json_finaltime['menuBook']['id']
                for menu_type_ in json_finaltime['menuBook']['menuList']:
                    menu_type_id = menu_type_['id']
                    menu_type_name = menu_type_['name']
                    if menu_type_id != original_type_id:
                        # response = get_main_detail(restaurant_id=restaurant_id, menuId=menu_type_id)
                        jsondata_raw_time = json.loads(response.text)
                        menu_json = jsondata_raw_time.get('data', {}).get('storepageFeed').get('itemLists', [])
                    else:
                        menu_json = json_finaltime['itemLists']
                    final_categories = []
                    for category_ in menu_json:
                        cat_id_original = category_['name']
                        cat_description = category_['description']
                        itemlist=category_['items']
                        category_obj = {
                            "category_name": cat_id_original,
                            "category_description": cat_description,
                            "items": []
                        }
                        for it in itemlist:
                            item_obj = {
                                "item_id": it.get("id", ""),
                                "item_name": it.get("name", ""),
                                "item_description": it.get("description", ""),
                                "item_price": it.get("displayPrice", ""),
                                "item_imageUrl": it.get("imageUrl", "")
                            }
                            category_obj["items"].append(item_obj)
                        final_categories.append(category_obj)
                try:
                    final_json = {
                        "restaurant_url": url_main,
                        "restaurant_details": rest,
                        "menu": final_categories
                    }
                    return final_json
                except Exception as e:
                    print(e)
            else:
                raise ValueError("`storepageFeed` not found in JSON data.")
        except (ValueError, json.JSONDecodeError, IndexError, KeyError) as e:
            resp_json['error'] = f"Internal server error. JSON parse issue: {e}"
    else:
        resp_json['error'] = f"Response issue: {response.status_code if response else 'No response received'}"
    return resp_json


# if __name__ == '__main__':
#     url = 'https://www.doordash.com/store/fresco-pizza-&-shawarma-san-francisco-25096354/'
#     print(json.dumps(get_menu_details(url_main=url)))
