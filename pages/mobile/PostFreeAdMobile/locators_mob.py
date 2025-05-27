from selenium.webdriver.common.by import By

class AddPropertyLocatorsMob:
        

        # Locators of location tab

        cookies=(By.XPATH,"//div/button[@id='cookie-consent-accept']")
        property_type = (By.ID, "listing-type-residential")       
        next_button=(By.XPATH,"//div[@class='mt-5 text-center ']//button[@type='button']")
        id_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
        address_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")           
        mob_cookies=(By.XPATH,"//div//button[@id='cookie-consent-accept']")      
        
        country=(By.ID,"country")
        state=(By.ID,"state")
        city=(By.XPATH,"//select[ @id='city']")      
        
        house_num=(By.XPATH,"//input[@id='address' and @name='address']")
        street=(By.XPATH,"//input[@id='street' and @name='street']")        
        zipcode=(By.XPATH,"//input[@id='zipcode' and @name='zipcode']")        
        lat_mob=(By.XPATH,"//input[@id='latitude' and @name='latitude']")
        long_mob=(By.XPATH,"//input[@id='longitude' and @name='longitude']")
        success_message_location = (By.CSS_SELECTOR, "h5.fw-600")    # Please select the type of the property you would like to add , Enter Location
        save_next_button=(By.XPATH,"//button[@type='submit' and @id='btn-save-location']")
        
        
        # Locators of description tab
        success_message_description = (By.CSS_SELECTOR, "h5.sub-header")   # Description     
        title=(By.XPATH,"//input[@name='title' and @id='title']")      
        description=(By.XPATH,"//div//*[@id='description' and @name='description']")        
        prop_category=(By.XPATH,"//div//input[@id='categoryNew']")
        prop_type=(By.XPATH,"//div//input[@id='propertyTypeFreehold' and @name='property_type']")
        savenext_button=(By.XPATH,"//button[@type='submit' and @class='btn btn-warning btn-rounded px-5 btn-lg next-btn']") 
        
        property_price=(By.XPATH, "//input[@id='propertyPrice']")
        minimum_offer_price=(By.XPATH,"//input[@id='minimumOffer' and @name='minimum_offer_price']")
        exclusive_prop=(By.XPATH,"//div//input[@id='otherPlatformYes']")
        non_exclusive=(By.XPATH,"//div//input[@id='otherPlatformNo']")
        accpet_offer_greaterthan_minimum_price=(By.ID,"checkAcceptOffer")
        accept_offer_less_than_min_price=(By.XPATH,"//div//input[@name='accept_below_min_offer' and @id='accept_below_min_offerYes']")
        save_price=(By.XPATH,"//div//button[@type='submit' and @id='btn-save-price']")
        agent=(By.XPATH,"//div//input[@name='authorize_agent_check' and @id='checkAdv']")

        # Locators of listing tab
        success_message_listing = (By.CSS_SELECTOR, "h5.sub-header")  # Listing Details  Availability
        structure_type=(By.XPATH, "//div//select[@name='structure_type']")
        plot_size=(By.XPATH,"//div//input[@name='plot_size' and @id='LotSize']")
        carpet_area=(By.XPATH, "//div//input[@name='carpet_area' and @id='CarpetArea']")

        built_year =(By.XPATH, "//div//select[@name='year_built' and @id='YearBuilt']")
        bedroom= (By.XPATH, "//div//select[@name='bedrooms']")
        bathroom=(By.XPATH, "//div//select[@name='bathrooms']")

        select_day=(By.XPATH, "//div//select[@id='day' and @name='day']")

        availability_date=(By.XPATH, "//div//input[@name='available_date' and @id='handoverDate']")         
        
        ongoing_rental_yes=(By.XPATH,"//div//input[@name='has_rental_agreement' and @id='ongoingRentalAgreementYes']")
        continue_rental=(By.XPATH,"//div//input[@name='tenant_moving_out' and @id='TenantIntendYes']")
        monthly_rent=(By.XPATH,"//div//input[@name='tenant_rent' and @id='RentReceived']")
        annual_rent_increment=(By.XPATH,"//div//input[@name='annual_rent_increment' and @id='AnnualRentIncrement']")
        maintenance_fee=(By.XPATH,"//div//input[@name='maintenance_fee' and @id='MaintenanceFee']")
        annual_fee=(By.XPATH,"//div//input[@name='annual_fee' and @id='AnnualFee']")
        save_listing=(By.XPATH,"//div//button[@type='submit' and @id='btn-save-listing-details']")
        save_visit_slot=(By.XPATH,"//div//button[@type='button' and @class='btn btn-warning btn-rounded px-5 btn-lg  next-btn']")

        # Locators of Media tab
        success_message_media = (By.CSS_SELECTOR, "h5.sub-header")
        image=(By.ID,"fileInputImage")
        floor_plan=(By.XPATH,"//div//input[@type='file' and @id='fileInputFloorPlan']")
        uploaded_images_check=(By.XPATH, "//div/div[@id='imageListId']")
        if_image_uploaded=(By.XPATH,"//div[@class='card-body']")
       
       
        # Locators of Amenities tab  
        success_message_amenities = (By.CSS_SELECTOR, "h5.sub-header")
        amenities_list= (By.ID, "amenities_list") 
        amenity=(By.ID,"btn-check-outlined165")
        submit_button_valuation=(By.XPATH,"//div//button[@id='amenities_submit']")
        swal_msg=(By.XPATH,"//div[@class='swal-modal']//div[@class='swal-text']") 
        okay=(By.XPATH,"//div//button[@class='swal-button swal-button--confirm']")   

        # Locators of yield tab
        success_message_yield = (By.CSS_SELECTOR, "h5.sub-header")
        yield_yes=(By.XPATH,"//div//label[@class='btn btn-outline-primary btn-sm' and @for='YieldCapacityYes']")
        yield_yess=(By.XPATH,"//div//input[@name='has_yield' and @id='YieldCapacityYes']")
        yield_box=(By.XPATH,"//div//input[@name='yield_percentage' and @id='YieldPercentage']")
        yield_value_field=(By.XPATH,"//input[@id='current_prop']")
        current_prop_field=(By.ID,"current_prop")
        monthly_rent_field=(By.ID,"monthly_rent")
        button_calculate=(By.ID,"calculateYield")
        gross_yield_display=(By.ID,"gross_yield")        


        # Locators on docs tab
        success_message_docs = (By.CSS_SELECTOR, "h5.sub-header mb-3")
        upload_land_registry=(By.XPATH,"//div//*[@type='file' and @id='FILE_Land Registry title deeds']")       
        upload_env=(By.XPATH,"//div//*[@type='file' and @id='FILE_Environment report']")
        upload_drainage=(By.XPATH,"//div//*[@type='file' and @id='FILE_Drainage & Water Search']")

        land_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Land Registry title deeds']")
        env_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Environment report']")
        local_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Local Authority Search']")

        # Locators on EAP Package tab
        success_message_eap_package = (By.CSS_SELECTOR, "h5.sub-header")
        percentage=(By.XPATH,"//input[@id='percent_sign']")
        inform_eap=(By.XPATH,"//div//input[@name='informEAP'  and @id='informEAP']")
        consent_checkbox=(By.XPATH,"//div//input[@name='tNc'  and @id='tNc']")
        submit_eap=(By.XPATH,"//div//button[@name='submit'  and @id='btn-submit']")
        referral_checkbox=(By.XPATH,"//div//input[@name='referredBy' and @id='referredBy']")
        referral_code=(By.XPATH,"//div//input[@name='referral_code' and @id='referral_code']")

        # Locators on preview page
        success_message_preview = (By.XPATH, "//div[@class='col-sm-12 col-md-12 pt-2']//h4")
        alert_msg=(By.XPATH,"")
        terms_condn=(By.XPATH,"//div//input[@id='accept_terms']")
        sign_agrmnt=(By.XPATH,"//div//button[@id='btn-sign-agreement']")
        alert_msg_to_submit_property=(By.XPATH,"//div[@class='col-12']//p[@class='alert alert-warning']")
        alert_msg_to_complete_profile=(By.XPATH,"")
        accept_term_chk=(By.XPATH,"//div/input[@id='accept_terms']")
        submit=(By.CSS_SELECTOR,".btn btn-warning btn-rounded m-2 sticky-button-submit")
        submit_button=(By.XPATH,"//div//button[@id='submit-property-button']")
        submit_popup=(By.XPATH,"//p[contains(text(), 'submitted')]")

        # Locators on My Properties Page
        view=(By.XPATH,"//div//a[@class='btn btn-primary btn-rounded btn-sm'][1]")


        # Locators of Valuation 
        success_message_valuation_description = (By.CSS_SELECTOR, "h4.blue-color")
        success_message_valuation_listing = (By.CSS_SELECTOR, "h4.blue-color mb-1")
        success_message_valuation_media = (By.CSS_SELECTOR, "h4.blue-color mtooltip")
        valuation_media_upload=(By.XPATH,"//div//button[@name='property_images']")        
        valuation=(By.XPATH,"//div[@class='col-md-12']//button[@data-bs-target='#propertyEvaluation']")
        valuation_mobile=(By.XPATH,"//div[@class='valuation-bnr']//button[@class='btn btn-warning radius-12 px-4 shadow']")
        name=(By.XPATH,"//div//input[@id='username' and @name='username']")           
        email=(By.XPATH,"//div//input[@id='EmailId' and @name='email']")          
        submit=(By.XPATH,"//div//button[@id='submit_val' or @text()='Submit']")
       