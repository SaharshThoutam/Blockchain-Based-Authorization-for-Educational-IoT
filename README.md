# Blockchain-Based Authorization Mechanism for Educational Social Internet of Things

A Django-based academic prototype for managing users, teachers, IoT-device records, social rules, and temporary delegation policies, with a Solidity smart contract for storing evidence hashes.

## Project status

This repository is a cleaned and documented preparation of the supplied academic project. The Django application currently manages the authorization workflows through its database. The Solidity contract provides a separate evidence-hash storage mechanism; **the current Django views do not call the contract**.

The application models IoT devices in the database. It does not currently demonstrate live physical-device, MQTT, or sensor integration.

## Main technologies

- Python and Django
- Solidity
- Web3.py and py-solc-x
- Ganache (local Ethereum development network)
- HTML, CSS, JavaScript
- SQLite for local development

## Main modules

- **Admin:** manages student/teacher approvals, device records, social rules, and delegation policies.
- **Teacher:** manages device relationships, temporary delegations, and published messages.
- **Student:** views available devices and messages, responds, and views delegations.
- **Smart contract:** stores evidence identifiers, uploader addresses, file hashes, and timestamps.

## Local setup

1. Install Python 3.10+ and create a virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy `.env.example` to `.env` and set a new, private `DJANGO_SECRET_KEY`. Configure `DJANGO_ALLOWED_HOSTS` and `WEB3_PROVIDER` for your environment.
4. Run database migrations:

   ```bash
   python manage.py migrate
   ```

5. Start the development server:

   ```bash
   python manage.py runserver
   ```

## Smart contract (local development)

1. Start Ganache and configure the `WEB3_PROVIDER` URL.
2. Compile the contract:

   ```bash
   python compile_contract.py
   ```

3. Deploy it:

   ```bash
   python deploy.py
   ```

Keep deployment addresses and private keys out of source control. Recompile and redeploy for your own local chain.

## Security and limitations

- Use a fresh secret key and `DEBUG=False` outside local development.
- Review and strengthen role-based authorization before deployment; administrative actions must be restricted to authorized administrators.
- The supplied project has no meaningful automated test suite yet.
- The Django-to-smart-contract integration remains future work and must be implemented and tested before claiming end-to-end blockchain-backed authorization.
- This is an academic prototype, not a production-ready access-control system.

## Suggested learning path

1. Trace Django URL routes into views, models, and templates.
2. Understand registration, approval, login, and role-based navigation.
3. Follow device relationships and delegation-policy workflows.
4. Read `TaskContract.sol` and understand how evidence hashes are stored.
5. Implement and test a Web3.py service that connects Django workflows to the contract.
6. Add permission checks and automated tests for every role and sensitive action.

## License

No license has been added. Add one only after confirming that you have the right to publish the project source.
