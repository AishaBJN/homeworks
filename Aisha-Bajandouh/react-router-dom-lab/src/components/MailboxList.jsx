
import { Link } from 'react-router';

function MailboxList({ mailboxes }) {
  return (
    <div>
      <h1>Mailboxes</h1>
      <div className='list-holder'>
      {mailboxes.map(mailbox => (
          
          <Link to={`/mailboxes/${mailbox._id}`} key={mailbox._id} className="mail-box">
            {mailbox._id}
          </Link>
        ))}

        </div>

    </div>
  );
}

export default MailboxList;