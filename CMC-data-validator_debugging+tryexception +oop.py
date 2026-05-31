# %% [markdown]
# MC Data Validator — Debugging + try/except + OOP
# CMC section mein data validation bahut critical hai — galat data CDSCO rejection ka reason ban sakta hai. Ek class banao CMCValidator jisme method ho validate_batch(batch_id, potency, moisture, particle_size). Acceptable ranges: potency 98–102%, moisture below 0.5%, particle_size 10–100 microns. try/except use karo invalid data types ke liye (jaise string instead of number). Ek ValidationError custom exception banao jo raise ho jab koi value range se bahar ho. Logging se failures "cmc_errors.txt" mein save karo. 4 batches test karo — kuch valid, kuch invalid.

# %%
import logging
logging.basicConfig(filename = "cmc_error.txt", level = logging.DEBUG, format = "%(asctime)s - %(levelname)s - %(message)s")

#building a custom exception
class ValidationError(Exception):
    pass

class CMC_Validation:
    def validation_batch(self, batch_id, potency, moisture, particle_size ):
        print(f"\nValidating {batch_id}...")

        try:
            potency = float(potency)
            moisture = float(moisture)
            particle_size = float(particle_size)
        except ValueError as e:
            msg = f"Batch {batch_id} has invalid data type: {e}"
            logging.error(msg)
            print(f"Data type error :{e}")
            return

            try:
                if not 98<= potency <= 102:
                    raise ValidationError(f"Batch {batch_id} failed potency validation: {potency}%")
                if moisture >= 0.5:
                    raise ValidationError(
                    f"Moisture {moisture}% too high (max 0.5%)")
                if not 10 <= particle_size <= 100:
                    raise ValidationError(
                    f"Particle size {particle_size} out of range (10-100)")

                print(f"{batch_id} passed all validations.")
                logging.info(f"{batch_id} passsed all CMC check")

            except ValidationError as e:
                logging.warning(f"{batch_id} - failed :{e}")
                print(f"{batch_id} Failed : {e}")



#testing the validation
validator = CMC_Validation()
validator.validation_batch("Batch001", 99.5, 0.3,  45)    
validator.validation_batch("Batch002", 105,  0.3,  45)    
validator.validation_batch("Batch003", 99.5, 0.6,  45)    
validator.validation_batch("Batch004", 99.5, 0.3, 150)  





# %% [markdown]
# #THIS CODE IS GENERALLY NOT FULLY UNDERSTAND BY ME SO I AM PRACTISING IT.


