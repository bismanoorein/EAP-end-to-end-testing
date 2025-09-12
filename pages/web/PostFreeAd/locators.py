from selenium.webdriver.common.by import By

class AddPropertyLocators:        
        # Locators of location tab
        cookies=(By.XPATH,"//div/button[@id='cookie-consent-accept']")
        prop_residential = (By.ID, "listing-type-residential")
        prop_commercial=(By.ID,"listing-type-commercial")
        prop_land=(By.ID,"listing-type-land")
        save_and_next_button=(By.XPATH,"//button[@class='btn-warning  btn btn-rounded' and @id='saveProperty']")
        next_button=(By.XPATH,"//div[@class='mt-5 text-center ']//button[@type='button']")
        id_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='identity_proof']")
        address_proof=(By.XPATH,"//input[@class='form-control fileInput' and @name='address_proof']")           
        mob_cookies=(By.XPATH,"//div//button[@id='cookie-consent-accept']")
        map=(By.XPATH,"//*[@id='map']/div/div[3]/div[1]/div[1]")
        hidden_lat=(By.XPATH,"//*[@name='txtLatitude' and @id='lat']")
        hidden_long=(By.NAME,"txtLongitude")
        country=(By.ID,"country")
        state=(By.ID,"state")
        state_loc=(By.XPATH,"//div//span[@class='select2-selection__rendered' and @id='select2-state-container']")

        
        city=(By.XPATH,"//select[ @id='city']")
        #flat_number=(By.NAME,"flat_no")
        flat_number=(By.XPATH,"//input[@id='formatted_address_1' and @name='address']")
        flat_number_val=(By.XPATH,"//input[@id='flat_no' and @name='address']")
        house_num=(By.XPATH,"//input[@id='address' and @name='address']")
        street=(By.XPATH,"//input[@id='street' and @name='street']")
        pincode=(By.XPATH,"//input[@placeholder='Zip Code/Post code' and @id='postcode']")
        zipcode=(By.XPATH,"//input[@id='zipcode' and @name='zipcode']")
        latitude=(By.NAME, "txtLatitude")
        latitude_val=(By.XPATH, "//div//*[@name='latitude']")
        longitude=(By.NAME, "txtLongitude")
        longitude_val=(By.XPATH, "//div//*[@name='longitude']")
        lat_mob=(By.XPATH,"//input[@id='latitude' and @name='latitude']")
        long_mob=(By.XPATH,"//input[@id='longitude' and @name='longitude']")
        time_zone=(By.XPATH,"//select[@id='timezone']")
        success_message_location = (By.CSS_SELECTOR, "h5.text-warning")
        submit_button_tosavetab=(By.XPATH,"//button[@type='submit' and @id='btn-save-location']")
        
        # Locators of description tab
        success_message_description = (By.CSS_SELECTOR, "h5.text-warning")
        
        title=(By.XPATH,"//input[@name='txtTitle' and @id='txtTitle']")
        #description=(By.XPATH, "//div[@class='note-editable']")
        description=(By.XPATH,"//div//*[@id='txtDescription' and @placeholder='Description']")
        description_val=(By.XPATH,"//div//*[@id='description' and @placeholder='Description']")
        prop_status=(By.XPATH, "//div//select[@id='hotoffer_text' or @id='property_status']")
        prop_ownership=(By.XPATH,"//div[@id='slidingDiv']//input[@id='free_hold']")
        shared=(By.ID,"no_shared")
        asking_price=(By.XPATH, "//input[@id='txtPrice']")
        minimum_price=(By.ID, "txtMinimumOfferPrice")
        exclusive_prop=(By.XPATH,"//div[@id='pltfrms_listed_div']//input[@id='pltfrms_listed_no']")
        accpet_offer_greaterthan_minimum_price=(By.ID,"auto_accept_offer")
        accept_offer_less_than_min_price=(By.ID,"yes_min_offer")
        agent=(By.XPATH,"//input[@id='chk_sell_behalf_of_vendor' and @name='chk_sell_behalf_of_vendor']")

        # Locators of listing tab
        success_message_listing = (By.CSS_SELECTOR, "h5.text-warning")
        structure_type=(By.XPATH, "//div//select[@id='lstStructureType']")
        structure_type_val=(By.XPATH, "//div//select[@id='structureType']")
        carpet_area=(By.ID, "txtSizeNumber")
        carpet_area_val=(By.XPATH, "//div//*[@name='carpet_area' and @class='form-control only_number']")
        completed_yr =(By.ID, "lstYear")
        completed_yr_val=(By.XPATH,"//div[@class='mb-3']//select[@name='YearBuilt' and @class='form-select ']")
        bedroom= (By.ID, "txtBedrooms")
        bedrooms_val=(By.XPATH,"//div[@class='mb-3']//select[@name='bedrooms' and @class='form-select ']")
        bathroom=(By.ID, "txtBathrooms")
        bathroom_val=(By.XPATH,"//div[@class='mb-3']//select[@name='bathrooms' and @class='form-select ']")
        availability=(By.XPATH, "//div//input[@name='txtAvailableDate'  and @placeholder='dd-mm-yyyy']")
        availability1=(By.XPATH, "//div[@class='input-group']//input[@name='txtAvailableDate']")  
        date_css=(By.CSS_SELECTOR, ".date-input")  
        availability2=(By.XPATH,"//div//input[@class='form-control form-control-2 w-100 allowFutureDate date-input input active']")
        external_info=(By.ID,"txtExternalConstruction")        
        close_slot=(By.CSS_SELECTOR,"#slotsModal .btn-close")
        visit_modal=(By.ID, "btn-property-visit-modal")
        select_monday=(By.XPATH,"//div//ul//li[@class='nav-item']//a[@id='monday-tab']")
        select_time= (By.XPATH,"//div[@class='appointment-text']//label[@for='MONDAY0900']")
        start_time=(By.CSS_SELECTOR, "input[name^='start_time']")
        end_time=(By.CSS_SELECTOR, "input[name^=\'end_time\']")
        ongoing_rental_yes=(By.XPATH,"//div//input[@type='radio' and @id='yes_rental_agreement']")
        continue_rental=(By.XPATH,"//div//input[@type='radio' and @id='yes_continue_rental_agreement']")
        monthly_rent=(By.XPATH,"//div//input[@type='text' and @id='txtTenantRent']")
        annual_rent_increment=(By.XPATH,"//div//input[@type='text' and @id='annual_rent_increment']")

        # Locators of Media tab
        success_message_media = (By.CSS_SELECTOR, "h5.text-warning")
        image_drag_drop_zone=(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
        drop_ele=(By.XPATH,"//div//h5[@class='text-warning mtooltip'][1]")
        uploaded_images_check=(By.XPATH, "//div/div[@id='imageListId']")
        virtual_tour_input=(By.XPATH, "//div//*[@type='url' and @name='virtual_tour_urls[]']")
        

        # Locators of Amenities tab
        success_message_amenities = (By.CSS_SELECTOR, "h5.text-warning")
        amenities_list= (By.XPATH, "//div[@id='append_amenity']//*[@id='amenities_list']") 
        # submit_button_valuation=(By.XPATH,"//div//button[@id='amenities_submit']")
        swal_msg=(By.XPATH,"//div[@class='swal2-html-container' and @id='swal2-html-container']") 
        okay=(By.XPATH,"//div//button[@class='swal2-confirm swal2-styled']") 
        save_amenities=(By.XPATH,"//div//button[@id='saveProperty']") 

        # Locators of yield tab
        success_message_yield = (By.CSS_SELECTOR, "h4.text-warning")
        yield_yes=(By.XPATH,"//div//input[@class='yield']")
        yield_box=(By.XPATH,"//div//input[@id='yield_value']")
        yield_value_field=(By.XPATH,"//input[@id='current_prop']")
        current_prop_field=(By.ID,"current_prop")
        monthly_rent_field=(By.ID,"monthly_rent")
        button_calculate=(By.ID,"calculateYield")
        gross_yield_display=(By.ID,"gross_yield")
        


        # Locators on docs tab
        success_message_docs = (By.CSS_SELECTOR, "h5.text-warning")
        upload_land_registry=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='MQ==']")
        doc_zone=(By.ID, 'myuploadDocuments')
        upload_env=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='Mw==']")
        upload_local=(By.XPATH,"//span[@class='btn btn-primary upload_document' and @data-type='NQ==']")
        land_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Land Registry title deeds']")
        env_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Environment report']")
        local_doc_check=(By.XPATH, "//input[@class='floor_img_captions captions_labal text-truncate' and @value='Local Authority Search']")

        # Locators on EAP Package tab
        success_message_eap_package = (By.CSS_SELECTOR, "h4.text-warning")
        percentage=(By.XPATH,"//input[@id='percent_sign']")
        consent_checkbox=(By.XPATH,"//div//label//input[@id='pltfrms_consent']")
        consent_referral_code=(By.XPATH,"//div//label//input[@id='eap-refer']")
        referral_box=(By.XPATH,"//div//label//input[@id='refer-eap-text']")
        save_preview_button=(By.XPATH,"//div//button[normalize-space(.)='SAVE & PREVIEW']")

        # Locators on preview page
        success_message_preview = (By.XPATH, "//div//p[@class='alert alert-info']")
        
        terms_condn=(By.XPATH,"//div//input[@id='accept_terms']")
        sign_agrmnt=(By.XPATH,"//div//button[@id='btn-sign-agreement']")
        alert_msg_to_submit_property=(By.XPATH,"//div[@class='col-12']//p[@class='alert alert-warning']")
        alert_msg_to_complete_profile=(By.XPATH,"")
        accept_term_chk=(By.XPATH,"//div/input[@id='accept_terms']")
        submit=(By.CSS_SELECTOR,".btn btn-warning btn-rounded m-2 sticky-button-submit")
        submit_button=(By.XPATH,"//div//button[@type='submit' and @id='submit-property-button']")
        submit_popup=(By.XPATH,"//p[contains(text(), 'submitted')]")

        # Locators on My Properties Page
        view=(By.XPATH,"//div//a[@class='btn btn-primary btn-rounded btn-sm'][1]")


        # Locators of Valuation 
        success_message_valuation_description = (By.CSS_SELECTOR, "h4.blue-color")
        success_message_valuation_listing = (By.CSS_SELECTOR, "h4.blue-color mb-1")
        success_message_valuation_media = (By.CSS_SELECTOR, "h4.blue-color mtooltip")

        valuation_media_upload=(By.XPATH,"//div[@class='dropzone dz-clickable ui-sortable' and @id='myDrop']")
        
        valuation=(By.XPATH,"//div[@class='col-md-12']//button[@data-bs-target='#propertyEvaluation']")
        name=(By.XPATH,"//div//input[@id='username' and @name='username']")           
        email=(By.XPATH,"//div//input[@id='EmailId' and @name='email']")          
        submit=(By.XPATH,"//div//button[@id='submit_val']")
       